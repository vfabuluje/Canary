#!/bin/zsh
# Bring Canary to the FDIC's newest quarter and publish it, but only if every check passes (decision 0026).
# launchd runs this every Monday (infra/install_quarterly_refresh.sh); most weeks it finds nothing to do.
# No Claude API calls, no retraining. Only `git push` touches the live site, and it is the last step.
set -eu
setopt pipefail
cd "${0:A:h}/.."
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin" GIT_TERMINAL_PROMPT=0
py="$PWD/.venv/bin/python"; step="starting"; swapped=0
work=$(mktemp -d)

notify() { osascript -e "display notification \"$1\" with title \"Canary\"" >/dev/null 2>&1 || true; }
finish() {
  code=$?
  rm -rf "$work"
  if (( code != 0 )); then
    # The tree was clean when we started, so this only undoes our own files.
    if (( swapped )); then git restore --staged --worktree dashboard/data; git clean -fdq dashboard/data; fi
    echo "FAILED while $step (exit $code). The live site was not changed."
    notify "Quarterly update stopped while $step. The live site was not changed. See logs/refresh.log."
  fi
}
trap finish EXIT
echo "=== $(date '+%Y-%m-%d %H:%M')"

step="checking the repo is on a clean main branch"
[[ $(git branch --show-current) == main ]] && git diff --quiet HEAD
step="syncing with GitHub"
git pull --ff-only --quiet
[[ $(git rev-parse HEAD) == $(git rev-parse origin/main) ]]   # never publish someone's unpushed commits
git push --dry-run --quiet origin main                         # finds a broken sign-in now, not at quarter end

step="asking the FDIC for its newest quarter"
due=0; "$py" -m canary.refresh due || due=$?
if (( due == 3 )); then exit 0; fi
(( due == 0 ))

step="downloading from the FDIC"
for what in financials failures specialty concentration websites; do "$py" -m canary.ingest $what; done
step="updating the warehouse"
"$py" -m canary.upload
"$py" -m canary.athena_ddl
(set -a; source .env; set +a; cd warehouse; ../.venv/bin/dbt build --no-partial-parse --profiles-dir .)
step="scoring the banks"
"$py" -m canary.export_features
cp -R dashboard/data "$work/new"     # the export keeps already published reports it finds here
"$py" -m canary.dashboard export --out "$work/new"
step="checking the new numbers"
"$py" -m canary.refresh verify --old dashboard/data --new "$work/new"
step="running the tests"
swapped=1
rsync -a --delete "$work/new/" dashboard/data/
"$py" -m pytest -q

step="publishing"
quarter=$("$py" -c "import pandas as pd; print(pd.read_parquet('dashboard/data/banks.parquet').latest_report_date.max().date())")
git add dashboard/data
git commit --quiet -m "Dashboard data for the quarter ending $quarter"
swapped=0
if ! git push --quiet origin main; then
  git reset --quiet --hard HEAD~1    # drop only the commit just made, so next week starts clean and retries
  false
fi
echo "published $quarter"
notify "Canary now shows the quarter ending $quarter."
