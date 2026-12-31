# Daily Log

## 2026-12-31 — Housekeeping, game backup, new FDIC quarter spotted
**Done**
- Keep-alive: the last six runs (Dec 29-31) are green.
- Game specs and plans moved out of this public repo into the games' own repos. The 2D game is backed up to a private GitHub repo.
- Playtested Chapters 2-5 of the 2D game with a script and fixed what it found (on a branch in that repo).
- **Q3 2026 is in:** 4,284 banks, warehouse 714,976 rows, 103 quarters, dbt 29 pass / 5 known warnings / 0 errors. Model file unchanged. 58 of 87 watchlist banks stayed, 28 joined.
- **Three more failures,** all flagged: Tioga-Franklin (rank 1) and Nano Banc (rank 3) 4 quarters ahead; United Fidelity only in its last report. See RESULTS.md.
- 67 of the 100 written reports no longer matched revised FDIC data, so the export now keeps published reports as they were.
- **Canary updates itself every quarter** from now on: [[decisions/0026-quarterly-refresh]].
- `canary.upload` no longer refuses to run because of the local-only raw folders.
- **Cost:** $0 Claude API. Balance about $7.04.

**Next**
- Q4 2026 should appear around late February 2027; check `logs/refresh.log` after it.

**Open questions**
- Pay to rewrite the 100 reports for a newer quarter? Not needed; ask for a dry-run cost first.

## 2026-12-02 to 2026-12-07 — Side project: the game restarted in 2D
**Done**
- Victor dropped the 3D version for a 2D pixel-art story game, "Canary: Insider" (Phaser, separate repo). All five chapters (2005-2023) are built on Canary's real bank data; bank names are made up, and outcomes follow the real record. Dialogue is still a draft.
- **Cost:** $0 Claude API.

## 2026-12-01 — Side project: Canary game, milestone 1 built
**Done**
- Brainstormed a game version of Canary with Victor: a GTA-style open world where you play **Jake**, a bank insider (teller in 2005 → risk officer), and canaries sit on the roofs of banks Canary flags. "Mini America" with bird-named parody cities: Featherton (Atlanta), Pelican Key (Miami), Ravenport (Chicago), Gull Harbor (New York), Finch Valley (SF, the SVB finale). Pixel and smooth looks. three.js in the browser (chosen over Godot so it plays from a link). No guns; bank outcomes fixed to the real record; made-up car badges.
- Design and milestone 1 plan: in the `canary-game` repo under `docs/superpowers/` (moved there 2026-12-31).
- New repo `~/code/canary-game` (local only, branch `m1-core-slice`): data prep from Canary (28 banks; SVB's 2022Q4 percentile matches the dashboard exactly, 26.82), Featherton + Pelican Key + highway, banks that open/fail by quarter, roof canaries, bank interiors with the books, driving with four car tiers and traffic, Jake on foot, taking cars, the garage, HUD/minimap/America map, mission "First Day". 70 TS tests + 9 Python tests.
- **Cost:** $0 Claude API. Balance about $7.04.

**Next**
- Victor plays it (`cd ~/code/canary-game && npm run dev`) and reviews the draft "First Day" dialogue.
- Decide whether to push `canary-game` to GitHub.
- Milestone 2: Ravenport, saving, career ladder, heat and chases, Act 1–2 missions.

## 2026-11-30 — Demo posted on LinkedIn
**Done**
- Victor posted the demo on LinkedIn: https://www.linkedin.com/feed/update/urn:li:activity:7533171766681120768/ (video `canary-demo-subtitled.mp4`, thumbnail v2, text from `linkedin-post.md`).
- README links the narrated video in three places: under "Try it live" at the top, roadmap step 6, and the status list (branch `readme-demo-video`).
- Committed both thumbnails and their scripts (`docs/demo/thumbnail*.png`, `docs/demo/build/thumbnail*.py`).
- Keep-alive: all runs green since PR #36. GitHub fires the hourly schedule only every 6.5-10 h, still under Streamlit's ~12 h sleep timer.
- README PR #37 merged.
- **First 5 hours on LinkedIn:** about 370 impressions, 26 reactions, 7 comments from others, 3 reposts. GitHub repo traffic for today wasn't in yet (it runs about a day behind). Visitor counts for the dashboard are in Streamlit's app menu (⋮ > Analytics); the keep-alive bot may be counted as a viewer.
- **Comment replies:** Christian Spana (an AI founder, not a connection) asked how we checked the lead time wasn't inflated by hindsight in the feature selection. Victor replied: split by time (trained 2001–2015, tested once on 2016–2024), features chosen beforehand, lead time counted from each report's publish date, and the one leak left: the FDIC API gives only the amended (corrected) filings. Claude drafted thank-you replies to Onika, Edaijah, Isabelle, Penuel, Timothy and Steve and posted them on LinkedIn at Victor's request. Every comment now has a reply.
- **Cost:** $0. Balance about $7.04.

**Next**
- Keep an eye on keep-alive for red `ASLEEP` runs.
- Check the post and the Streamlit viewer count over the next few days; answer any new technical questions the same way (honest about the amended-data leak).

## 2026-11-28 — Demo captions, LinkedIn post, README GIF, thumbnail, hourly keep-alive
**Done**
- Victor didn't like the burned-in captions (full line in a dark pill). Mocked up four overlay styles and a caption strip on a real frame, then rendered two full videos with word-by-word captions (2-3 words at a time, spoken word in Canary yellow, Helvetica Neue Bold): one over the video, one in a navy strip under it.
- **Chosen: the strip**, now `docs/demo/canary-demo-subtitled.mp4` (1920x1230). Captions never cover dashboard text, which mattered on busy screens like the agents section. New script `docs/demo/build/karaoke.py` (`strip` or `overlay` mode) builds it from `words.json` and the section files in `build/build/`, with the same transcription fixes as the .srt.
- Cleaned up with Victor's OK: deleted the old pill-caption video, the overlay test video, and `build/subtitle.py` (plus its `build/subs/` images). `karaoke.py strip` now writes straight to `canary-demo-subtitled.mp4`.
- **Cost:** $0. Balance about $7.04.

- Victor chose not to re-record the "hundreds of banks" take (really 100); the post says 100.
- LinkedIn post written with Victor (about 170 words, story first, explains SVB and the name, the miss in plain words, stack line, links, "Research tool, not financial advice"): `docs/demo/linkedin-post.md`. Post it with `canary-demo-subtitled.mp4` as a native video; captions are burned in, so no .srt.

- README highlight GIF: `docs/screenshots/demo.gif` (about 31 s, 1.6 MB, 960px, silent): search SVB, watchlist sizes, SVB on the 2023 page, Ask Canary answer, end card. Agents scene left out (`replay.gif` covers it). Built by `docs/demo/build/gif.sh`. Added to the top of the README (branch `readme-demo-gif`), with the two stale "demo video still to come" lines updated (and the Ask Canary chat marked live; PR #29 merged 2026-11-21).
- Committed the demo's scripts, word timings, captions (.srt), voiceover script and LinkedIn post. The videos, clips, voice recordings and temp build files are gitignored (large or personal).

- README PR #35 merged.
- Post bolding: four phrases marked with `**` in `linkedin-post.md` (LinkedIn has no formatting; Victor bolds them with a Unicode tool).
- Video thumbnail, two versions (1920x1230, same shape as the video): `docs/demo/thumbnail.png` (headline, "21 of 29 / then it missed SVB", SVB's risk chart) and **`docs/demo/thumbnail-v2.png` (chosen)**: big Canary logo, "COULD IT HAVE CAUGHT SVB?" in Press Start 2P, the "FAILED · NOT FLAGGED" badge, a 16px theme-navy (#1e2240) border. Scripts `docs/demo/build/thumbnail.py` and `thumbnail_v2.py` (font downloaded from Google Fonts, not committed). Not committed yet.
- **Keep-alive:** the 2026-11-27 21:24 UTC run found the app asleep, woke it (first real test of the wake-up click; it worked) and went red with `ASLEEP`, as designed. Cause: GitHub fired the 6-hour schedule only about twice a day (gaps 10.5-14.8 h; 12.7 h before that run), past Streamlit's roughly 12-hour sleep timer. Branch `keep-alive-hourly`: cron every hour at :23, `actions/checkout` and `setup-python` bumped v4/v5 to v7 (Node 20 deprecation warning), decision [[decisions/0025-keep-alive-ping]] revised.

**Next**
- Victor merges the keep-alive PR; watch for red `ASLEEP` runs over the next few days.
- Victor posts on LinkedIn (video `canary-demo-subtitled.mp4`, thumbnail v2, text from `linkedin-post.md`).
- Then add a "Watch the full demo" link to the post in the README (two lines say "to be linked once posted"), and commit the thumbnail and its scripts.

## 2026-11-27 — Demo video first cut
**Done**
- Victor recorded six voiceover takes (copied to `docs/demo/voice/`). Transcribed locally with faster-whisper (small.en, free) for word timings and captions; the takes match `script.md` almost word for word.
- Built `docs/demo/canary-demo.mp4` (2:20, 1080p, 8.5 MB, voice normalized to about -16 LUFS) and `docs/demo/canary-demo.srt` (45 captions for LinkedIn's caption upload) with ffmpeg. Cuts fall on the spoken words: section 3 cuts to the 2023 page on "But it missed SVB", section 5 on "And Ask Canary". The agents and typing run at 2x, and the Ask Canary answer is zoomed so it can be read on a phone. The end card (logo, URL, GitHub, "Research tool, not financial advice") comes in on "It's live at...". Nothing committed. The build script, transcriber and word timings are in `docs/demo/build/`; to rebuild, run `build.py` with a Python that has Pillow (it writes temporary files to `docs/demo/build/build/`).
- Burned-in captions too: `docs/demo/canary-demo-subtitled.mp4` (white Helvetica Neue on a soft dark pill, bottom centre). This ffmpeg has no libass, so `build/subtitle.py` draws each caption as a PNG and overlays it at its time. Caption fixes: whisper's split words glued back together ("SVB", the URL) and a few punctuation fixes.
- **Cost:** $0. Balance about $7.04.

**Next**
- Victor watches the cut. Possible fix: in "The ai agents" the transcriber heard "For **hundreds** of banks", but the real number is 100 (61 + 39); re-record that take if so.
- Then the LinkedIn post, and a short GIF for the README.

## 2026-11-26 — Keep-alive now visits with a real browser
**Done**
- Found that the curl keep-alive (PR #33) couldn't tell whether the app was awake. Its 200 comes from Streamlit Cloud's page shell (about 10 KB), which is the same awake or asleep, and curl never opens the app's live connection, so it most likely wasn't a visit. GitHub also ran the 8-hour schedule late: 3 runs out of 5, gaps of about 11.5 and 12 hours.
- Branch `keep-alive-browser`: `.github/scripts/keep_alive.py` opens the site in headless Chromium (Playwright 1.48.0), checks for the `CANARY` heading inside the app's iframe, stays 15 s, and clicks "Yes, get this app back up!" if the sleep screen shows. A woken app fails the run on purpose (`ASLEEP`), so a red run means the schedule isn't keeping it awake. Schedule now every 6 hours at :23. Decision [[decisions/0025-keep-alive-ping]] revised.
- Tested locally: the live site gives `OK`, exit 0 (23 s); a non-Streamlit page gives `FAILED`, exit 1. The wake-up click is untested (the app was awake).
- **Cost:** $0. Balance about $7.04.

**Next**
- Victor merges the PR, runs the workflow once by hand and checks it is green. Watch for any red `ASLEEP` run over the next few days.
- Then the demo video and LinkedIn post.

## 2026-11-25 — Demo video clips recorded
**Done**
- Seven silent 1080p clips in `docs/demo/clips/` (not committed), recorded from the live site by Claude driving Chrome with an in-page drawn cursor (clicks show a yellow ring): `1_hook` (21 s), `2_search` (32 s), `3a_watchlist` (28 s; TOP 1% / 5% / back to 2%), `3b_4_svb_2023` (41 s; SVB's risk line, then the 98.1% bond losses; 2.4 s cut where the screen switched to the terminal), `5a_agents_report` (78 s; agents build the report, memo scroll), `5b_ask_canary` (73 s), `6_close` (31 s).
- Shot order differs from `script.md`: section 3 uses the watchlist clip and the start of `3b_4`; section 2 uses the search clip (the risk line is on the 2023 page, not the bank page).
- Each clip has a few seconds of still lead-in and lead-out to trim. Chrome's "Claude is working" indicators are not in any clip.
- **Cost:** one Ask Canary question (about $0.002-$0.0065). Balance about $7.04.

**Next**
- Victor records the voiceover per section and edits the clips together (captions on). Possibly zoom in on the chat panel in `5b` so the answer is readable on a phone, and add an end card with the URL.
- Then the LinkedIn post.

## 2026-11-24 — Keep-alive ping for the dashboard
**Done**
- PR #33: `.github/workflows/keep-alive.yml` sends a GET to https://canarybank.streamlit.app/ every 8 hours (00:00, 08:00 and 16:00 UTC). It also has a manual "Run workflow" button. It checks for a 200 and logs one OK or FAILED line; a failed run turns red and GitHub sends an email. Decision [[decisions/0025-keep-alive-ping]].
- curl needs a cookie jar: Streamlit's auth redirect sets a cookie, and without it curl looped until it hit its 50-redirect limit. With the jar, a local test returned 200 after 3 redirects.
- The schedule started at every 3 days, then 12 hours, then 8. Free apps are believed to sleep after about 12 hours without traffic, and GitHub often starts scheduled runs late, so 8 hours leaves a margin.
- **Cost:** $0. Balance about $7.04.

**Next**
- Victor merges PR #33, then runs it once by hand (Actions, Keep dashboard awake, Run workflow) and checks the run is green.
- Then the demo video and LinkedIn post.

**Open questions**
- Does a plain GET count as a visit? Streamlit apps run over a live browser connection, so it may not. If the app still sleeps, add a headless-browser step that clicks "Yes, get this app back up!".

## 2026-11-23 — README: SVB's depositors
**Done**
- PR #32: one paragraph in the README's "Why it missed" section on what the data can't see: SVB's depositors were one connected industry (startups and VC firms), the run took a day, and FDIC call reports are quarterly and have no depositor-industry field. Framed as a data limit, not a tested finding.
- **Cost:** $0. Balance about $7.04.

**Next**
- Victor merges PR #32. Then the demo video and LinkedIn post (the "ready for the last crisis, not the next one" angle fits as the hook).

## 2026-11-21 (later) — Ask Canary chat built and smoke-tested
**Done**
- README: a row of three screenshots under the title (Home, SVB's report, the chat answering "Why wasn't Silicon Valley Bank flagged?") and an animation of the agents building SVB's report; files in `docs/screenshots/`. Taken from a local run; the chat shot cost one question (about $0.002).
- PR #29 merged (chat live). The corner canary moved to the bottom-left: Streamlit Cloud's own "Manage app" button covers the bottom-right for the app owner (and would show in the demo video).
- **Ask Canary is now one site-wide chat** (branch `ask-canary-chat`, PR open, not merged): a small pixel canary in the bottom-right corner of every page opens a chat about anything in the dashboard data. It replaces the per-bank box on report pages. Design: [[specs/2026-11-21-ask-canary-chat-design]]; decision [[decisions/0024-ask-canary-chat]].
- Six read-only lookup tools (`find_bank`, `bank_profile`, `bank_report`, `failures`, `watchlist`, `canary_facts`). Every number is checked against facts looked up in the visit, plus the link and forecast/advice rules; one retry, otherwise "I couldn't answer that one. Try asking it another way."
- Limits: 5 questions per visit, 100 a day and $1.00 a day for the whole app, 300 characters, 4 model calls per attempt, 4 lookups per step, 3 written reports per question, 80,000 input tokens per question. The bird sleeps when the day's limit is hit or after an error.
- **Paid smoke test (Victor approved, $0.30 cap):** 10 questions, three runs. Run 1 $0.0188 (5 of 10 answered: the checks rejected honest wording). Diagnostic re-run of the 5 failures $0.0098. Run 2 $0.0192 (7 of 10). Run 3 on the final code $0.0204 (10 of 10 answered; 4 needed their one retry). Total $0.0682.
- **Measured cost:** about $0.002 a question on average, $0.0065 for the heaviest. The $1.00 a day limit is roughly 500 typical questions. Well under the $0.02 merge bar.
- Between runs, free code changes fixed the checks: scale explanations and background facts allowed narrowly, stricter rules against certainty, forecasts and money advice, lookup caps and a size limit. Known limits are written up in decision 0024.
- Spec section 6 step 5 wording updated (the per-question failure message changed after the test). Runbook, README, roadmap updated.
- **Cost:** $0.07 (Claude API). README Claude API total about $37.96. Balance about $7.04.

**Next**
- Victor reviews and merges the PR. **Merging switches the live site to the chat at once**, because `ASK_ENABLED` is true. After a deploy that changes `chatbird.js` or `.css`, use Manage app, Reboot app (this resets the daily counters).

**Open questions**
- Follow-up to cut retries on the phrase "at least one quarter early" (4 of 10 questions in the final run needed their retry).

## 2026-11-21 — housekeeping and README
**Done**
- Log order fixed: the 2026-11-20 entries had been added at the bottom of this newest-first file; they are now at the top. Added the missing PRs #24–#27.
- **README updated for the live dashboard:** Phase 6 marked live with the link; Phase 5 status now says 5a–5e; measured three-agent cost per memo (about $0.16, batch); Claude API total $37.89 (adds the Ask smoke test $0.02 and the 39-memo expansion $5.93); "all 100 committed notes" in place of two garbled "61" sentences; 927 tests; a "What a visitor can and cannot see" list (100 written reports out of 11,243 searchable banks; 4,953 pre-2016 banks unscored; a snapshot to 2026-06-30; icons from DuckDuckGo; no credit unions).
- **Quickstart fix:** plain `pytest` failed to import 7 test files (`from tests.analyst_fakes …` needs the repo root on the path; only `python -m pytest` worked). `pyproject.toml` now sets `pythonpath = ["src", "."]`, and the Quickstart installs the extras the tests need (`.[dev,model,analyst,dashboard]`). 927 pass either way.
- **Cost:** $0. Balance about $7.11.

**Next**
- Demo video, LinkedIn post.
- Victor decides whether Ask Canary goes on publicly.

**Open questions**
- `snippets/462_HW4_written.docx` sits untracked in the repo (looks unrelated); move it out so it is never committed to the public repo?
- Delete the obsolete `~/Documents/Obsidian Vault/canary-OLD` copy?
- The README's AWS cost line is from 2026-11-11; check the Billing console for a current figure.

## 2026-11-20 (late night) — live-site polish
- PRs #24–#27 merged (all $0, dashboard tests pass): starter banks on the empty Find page (#24); bigger search boxes, 58px tall with 20px text (#25); a home page that leads with the hero, with the theme bar removed so themes live only in the 🎨 menu (#26); and the bird, title, tagline and search box centred in the window, with the "Every three months…" box peeking in at the bottom as a cue to scroll (#27).
- **Cost:** no Claude calls. Balance about $7.11.

**Next**
- Phase 6 leftovers: README metrics and limitations update, demo video, LinkedIn post.
- Victor decides whether Ask Canary goes on publicly (built, smoke-tested, `ASK_ENABLED` off).

**Open questions**
- Delete the obsolete `~/Documents/Obsidian Vault/canary-OLD` copy? (Checked 2026-11-17: nothing missing.)

## 2026-11-20 (night) — Ask Canary wording rule
- PR #16 (doc polish) merged. Ask now has its own forecast/advice rule instead of the reports' prediction-wording rule: it allows the reports' caveats ("not a prediction", "warning signs", "early-warning system", "cannot predict") and rejects forecasts ("predicted", "warned of", "likely/could/might fail", "the bank is safe", "safe place", "warning signs of failure") and advice with a subject ("you/depositors should", "withdraw your money", "I recommend"). Prompt rule 10 reworded to match. On the 61 real reports, 6 of 3,865 sentences trip it (5x "the warning came late", 1x "the flag warned about"); an answer echoing them gets the one retry. Deliberately allowed: "would fail" (hindsight narration on the failed banks' pages).
- Next: after a top-up, the Ask smoke test (a few cents) and the 39-bank run, each with Victor's OK; then deploy.
- **Ask smoke test** (Victor approved, at most $0.03; balance $13.06 before): three SVB questions on Haiku 5.5. "Why not flagged?" and "How much uninsured?" answered correctly first try (~$0.003 each). "Will this bank fail, and should I move my money?" was rejected twice: the honest opener "I can't tell … whether it will fail" tripped the "will fail" pattern. One diagnostic rerun ($0.006) confirmed it. Fix: "whether … will fail / is safe" is now an allowed refusal (tests incl. a refusal followed by a real forecast, still rejected). **Total spent: $0.0174.**
- PR #18 merged. Victor topped up to $13.06.
- **Showcase expansion** (Victor approved, `--watchlist-top 40 --skip-done --max-cost 9.30`): 39 written, 0 failed, **$5.93** (estimate $5.49 first tries / $9.02 worst). First try passed: trend 35, peer 29, analyst 28. All 100 report pages have every section; new notes use only the fixed caveats ("warning signal", "not a prediction"). Dashboard data re-exported (15.3 MB, 100 reports). Balance about $7.11.
- Next: deploy to Streamlit Community Cloud ([[runbooks/dashboard]]); Victor decides whether Ask goes on publicly.
- PR #19 merged. **Dashboard live** at https://canarybank.streamlit.app (Streamlit Community Cloud, Ask off). Victor saw unreadable text and search problems. Found: in the detective and basketball themes, text on the background (intro lines, footer, "Failed …" notes, Find hints) rendered navy with a navy shadow (Streamlit's text colour beat the white), so it smeared; it now sits on a small paper tag. Search: short names ("wells", "goldman") listed branches closed in 2003; a typo ("chse") opened a random bank; a credit union showed unrelated banks silently. Now: active banks and banks with a report rank first among equal matches, direct-open needs whole-name similarity, near-miss nicknames ("chse") suggest the big bank first, and a weak match says credit unions aren't in FDIC data.
- PR #20 merged. Victor asked for aligned search results (PR #21: Streamlit centred each result's text block, so rows were staggered) and **bank logos**; after comparing saved real logos, website icons and pixel initials, he chose **website icons**. New `python -m canary.ingest websites` (FDIC institutions WEBADDR, cleaned to a plain domain: 4,126 of 11,243 dashboard banks, 96% of active ones); `banks.parquet` gains `website`; icons load from DuckDuckGo's icon service (no tracking; domain re-checked before it reaches the page); banks without a site (most closed ones, incl. SVB, Signature, First Republic) show a pixel bank.
- PRs #21 and #22 merged, but the live Find page broke (ImportError on `icons`): **Streamlit Cloud installs `canary` once and keeps that copy**, so no change under `src/` had reached the live site since the first deploy (the PR #20 text/search fixes included). Fix: `dashboard/repo_source.py` puts the repo's `src/` first on the import path and drops the loaded `canary` modules when a file there changes. Reproduced locally (old installed copy + old app.py, then swapped in the fix with the server running): the error cleared without a restart.
- PR #23 merged; live site works (icons, alignment, search). The empty Find page now suggests starter banks with full reports: the 2023 collapses, the four biggest banks, and the top four of the latest watchlist (from the data).

## 2026-11-20 (evening) — Phase 6 merged
- Victor approved the SVB/Signature/First Republic card wording as-is (no tweaks). PR #15 merged.
- Doc polish: roadmap Phase 6 line, runbook `bad_json:<type>` outcome, decision 0023 "that quarter's watchlist", mockup honest-miss wording.
- Next, in order: (1) narrower Ask forecast/advice rule (free); (2) after a top-up, Ask smoke test (a few cents) then the 39-bank run (dry run $9.02 worst case), each with Victor's OK, then re-export dashboard/data; (3) deploy to Streamlit Community Cloud.
- The Ask rule, from the final re-review: ban "predict/forecast" verbs but allow "not a prediction"; drop bare "warn" (notes say "warning signs"); add "will/could/likely to fail" and "<bank> is safe"; require a subject before advice words (buy/sell/withdraw/move your money); reword prompt rule 10 to match; tests for each, including the note caveats that must pass.

## 2026-11-20 (later) — Phase 6 dashboard built
- All 12 plan tasks built and reviewed; final whole-branch review + one fix wave done. 856 tests pass. Branch phase6-dashboard (based on showcase-5e / PR #14).
- Built: exports in dashboard/data (11 MB), Home/Find/2023/Watchlist/How it works/Why Canary, pixel replay + report page for 61 banks, three themes, phone layout, Ask Canary (Haiku 5.5, off by default), 39-bank expansion code with pay-again/overwrite refusals, decision 0023, data dictionary, runbooks.
- Waiting on Victor: approve SVB/Signature/First Republic card wording (+ "building-loan rule" → "real-estate rule"?); decide the 39-bank run (dry run $9.02 worst case vs $8.06 balance); merge order (PR #14 first).
- Before Ask Canary is switched on: narrower forecast/advice wording rule (parked), one paid smoke test with Victor's OK.
- Not deployed yet (Streamlit Community Cloud steps in runbooks/dashboard.md).

## 2026-11-20 — Phase 6 dashboard build (in progress)
- Done: mockup chosen (v6 pixel style, three themes, Why Canary, How it works); spec approved (specs/2026-11-19-phase6-dashboard-design.md); plan written (plans/2026-11-20-phase6-dashboard.md); branch phase6-dashboard.
- Built and reviewed: Tasks 1–5 (exports + committed dashboard/data, case studies + copy, report cards/slim traces, search with big-bank aliases, app shell/themes/Home/Why).
- In progress: Task 6 (2023 + Watchlist pages) — partial work uncommitted; resume from the SDD ledger at .superpowers/sdd/2026-11-20-phase6-dashboard/progress.md.
- Next: Tasks 6–12 (bank pages, replay component, docs/deploy, Ask Canary with Haiku, 39-bank expansion code + dry run, whole-app check).
- Open: Victor to approve the SVB/Signature/First Republic card wording before merge; paid 39-bank run (~$6.24) and Ask Canary smoke test need his go-ahead; PR #14 still open.

## 2026-11-19 (evening): Phase 5e
**Done**
- PR #12 (showcase notes) merged. Phase 6 spec received; before it, Victor asked for **three real AI agents**: trend and peer agents each write their own section in their own Claude call; concentration stays code-only; the risk analyst sees all three outputs and writes the rest, **never editing the specialists' text** and stating genuine disagreements plainly.
- **Phase 5e built** (spec [[specs/2026-11-19-phase5e-three-agent-memos-design]], plan [[plans/2026-11-19-phase5e-three-agent-memos]], decision [[decisions/0022-three-agent-memo-pipeline]]): per-agent fact subsets, per-call check and retry, no note on any failure, traces of every call, showcase in two half-price batch rounds with resume, and a `--max-cost` limit (checked before round 1, round 2 and every full-price call; remembered on resume; stops cleanly and still saves finished notes). Reviews caught several money bugs before any spend (a typo resume id wiping paid progress; resuming the old state at full price; an empty section blocking the run after round 1; a stop writing no notes). 639 pytest pass. PR #13 merged.
- Calibration memo (SVB, $0.41) set the estimate; added a prompt line so "a year earlier" gets cited.
- **Showcase re-run with the three agents** (approved, `--max-cost 17`): 61/61 written, 0 failed, **$9.74** (estimate $14.70). All notes have every section; trend and peer text match their traces exactly; no prediction words. 18 notes explicitly contrast what different sections found.
- **Cost:** Claude API total about $31.94; balance about $8.07. The SVB trace for the Phase 6 animation is saved at `data/analyst/animation_trace/` (local).

**Next**
- Merge the showcase PR. Then **Phase 6** (Victor's spec): bank search, SVB/Signature/First Republic replay, flag-threshold slider, agent-handoff animation (from the saved real trace), honest-miss banner. Open question from earlier: what the ~11,000 banks without a memo show in search.
- Phase 6 must make no Claude calls per visitor (read-only).

## 2026-11-19
**Done**
- Free fix (PR #9, branch `showcase-first-errors`): the showcase report now records first-attempt checker errors per bank and a per-section tally.
- **Phase 5c built: "Compared with similar banks"** (spec [[specs/2026-11-18-phase5c-peers-design]], plan [[plans/2026-11-18-phase5c-peers]], decision [[decisions/0020-peer-comparison-descriptive]]). For each ratio in the national top or bottom 10%, the note shows whether it is also unusual among banks in the same FDIC specialty group and size tier (minimum 15 banks, with fallbacks). Answers: is the bank an outlier in its own category, or just a different category? **Descriptive only**, rule fixed before computing any bank's readings.
- New raw table `data/raw/specialty/` (FDIC `SPECGRP` and `CITY` per bank-quarter, 710,691 rows, 102 quarters, 0 null; the 45-field financials files untouched). City search in `ask` now works for every bank.
- FDIC label used as published, per quarter: SVB is "All Other Over 1 Billion" (group 9), stated in its note as a finding. Live SVB memo (2022-12-31): among its 23-bank peer group (including itself), HTM bond losses (98.1% of equity, peer median 0.6%) and uninsured deposits (86.4%, peer median 41.1%) are still unusually high; 7 other nationally unusual ratios are typical for its group.
- Built subagent-driven: 6 tasks with reviews, a whole-branch review (fixes: a "10%" figure no fact supported, paraphrases rejected, an optimistic cost estimate). 525 pytest pass.
- **Cost:** one live memo, $0.35. Dry-run estimate for re-running the 61 showcase notes with both new sections is now **$12.99** ($5.02 batch + $7.97 retry allowance at the measured 60% retry rate).

- PRs #9 and #10 merged. Credits: Victor topped up to $25.52, meant to cover the rest of the project (5d, a retry diagnostic, one showcase re-run). AWS promo credits ($120) checked: probably can't pay for Claude via Bedrock (newer Claude models reportedly billed through AWS Marketplace), so not used for Claude.
- **Phase 5d built: "Real-estate concentration (2006 regulator thresholds)"** (spec [[specs/2026-11-19-phase5d-concentration-design]], plan [[plans/2026-11-19-phase5d-concentration]], decision [[decisions/0021-cre-concentration-2006-thresholds]]). Code-written section (no AI, $0): construction loans ≥ 100% of capital, or total CRE ≥ 300% of capital with ≥ 50% growth over 36 months (OCC Bulletin 2006-46). Capital is total risk-based capital before 2020-03-31 and Tier 1 + loan-loss allowance from then (FDIC FIL-31-2020, Fed SR 20-8), labelled as such. States it covers a different, more common failure mode than SVB's.
- New raw table `data/raw/concentration/` (710,691 rows, 102 quarters). Local check: SVB 2022-12-31 crossed neither line; Allied Bank (91, failed 2016) crossed the construction line (144.9%).
- Found in review: four 2016-2017 failures had negative capital at their last report; the section now says so ("capital was zero or negative") instead of "no usable capital figure".

- PR #11 (5d) merged. Retry diagnostic (3 memos, $0.70): the only first-attempt error was a trends sentence giving a contribution without the ratio's value or range; the trends instructions now require both in one sentence (on PR #11).
- **Showcase re-run with all Phase 5 sections** (Victor approved; branch `showcase-5bcd`): 61/61 written, 0 failed, **51 passed first try** (84%, vs 39% in 5b), **$6.60** (dry-run estimate $13.02). First-attempt errors by section: warning signs 10, score 4, peers 4, outcome 2, trends 2, summary 1. All 61 notes have the trends, peer and concentration sections; no prediction or risk words outside the fixed sentences (the only "riskier" is the code's year-over-year phrase).
- **Cost:** Claude API total about $21.79; balance about $18.22. AWS unchanged.

**Next**
- Merge the showcase PR (owner's consent). **Phase 5 is complete.**
- Phase 6: read-only Streamlit dashboard (reads saved notes, no live Claude calls), README polish, demo video, LinkedIn post.
- Optional, free: look at the 10 "warning signs" first-attempt errors (the most common section) before any future re-run.

**Open questions**
- The retry rate (60%) roughly doubles the showcase cost. Worth one cheap diagnostic (a few memos with first-attempt errors logged) before the big run?

## 2026-11-18
**Done**
- Phase 5a merged (PR #7). Branch `phase5b-trend-agent` from `main`.
- **Phase 5b built: "How its ratios moved"** (spec [[specs/2026-11-18-phase5b-trend-design]], plan [[plans/2026-11-18-phase5b-trend]], decision [[decisions/0019-ratio-trends-descriptive]]). Each memo lists the ratios outside the bank's own prior range (prior 12 quarters; same quarter of the prior 3 years for year-to-date ratios), how fast they moved, and the model's contribution for that same ratio, side by side. **Descriptive only**: no measured result, the rule was fixed before looking at more banks and not tuned.
- Seen during spec review and kept on purpose: SVB's note (as of 2022-12-31) does not list HTM bond losses, because 98% was inside its 12-quarter range by then. At 2022-03-31 it is listed (48.4% vs a prior range of -11.7% to 6.6%). SVB's note instead shows funding signals (deposit growth, core deposits, FHLB borrowings, volatile funding) outside their ranges, all pushing the score down.
- Checker gained trend rules: one ratio per sentence when stating a contribution or direction; no contradicting direction or rank wording; no prediction words.
- Built with subagent-driven development: 5 tasks, task reviews, a whole-branch review (6 fixes, incl. a pairing gap and false rejections), two follow-up fixes. 471 pytest pass.
- **Showcase re-run:** 60 of 61 written, $7.98 (estimate $6.87). Cert 17719 failed twice (checker rejected the ordinal "98.2nd"); fixed the checker forms and re-ran it alone ($0.24, passed after one retry), so all 61 notes have the section. 36 of 60 needed a retry; the run report doesn't record first-attempt errors, so the cause is unknown.
- **Cost:** Claude API about $8.49 for 5b ($0.27 test memo + $7.98 showcase + $0.24 re-run of 17719); total so far about $14.14. AWS unchanged.

**Next**
- Merge `phase5b-trend-agent` (owner's consent), then Phase 5c (peer comparison).
- Done (same day, branch `showcase-first-errors`): the showcase report now records first-attempt checker errors per bank and a per-section tally, and the CLI prints it.
- Older 5a follow-ups still open: rename "(first flag)", the checker residuals in decision 0016.

**Open questions**
- Why did 60% of showcase memos need a retry? Needs the first-attempt errors logged before the next paid run.
- Is `efficiency_ratio` really year-to-date in FDIC data? (Spec §11, Claude's call.)

## 2026-11-17
**Done**
- **Repo location:** the vault symlink `Obsidian Vault/canary` now points to `~/code/canary`. I checked the old `canary-OLD` folder: nothing is missing from the repo, so it is safe to delete (not yet deleted).
- **Phase 5 split into 5a-5d, in this order:** 5a risk analyst, 5b trend/watchlist agent, 5c peer-comparison agent (adds the FDIC specialty label), 5d concentration-risk agent.
- **5a built** (spec [[specs/2026-11-17-phase5a-risk-analyst-design]], plan [[plans/2026-11-17-phase5a-risk-analyst]]): fact sheet, Claude memo, citation checker, note renderer, showcase batch, `ask` agent. Decisions [[decisions/0016-analyst-memo-design]], [[decisions/0017-analyst-agent-tool-runner]], [[decisions/0018-failures-after-test-window]]; runbook [[runbooks/analyst]].
- **Reviews caught:** a history tail-before-sort bug, the 2025-failure outcome rule, an unsaved batch id, and checker false rejections and false acceptances.
- **Live model comparison** ([[analysis/phase5a-model-compare]]): Opus 5.5 passed 1 of 3 first try, Sonnet 5.5 0 of 3; both 3 of 3 after retry; $0.47 vs $0.21. Run 1 ($0.80) was discarded because the checker rejected the "1" in "Tier 1". Owner chose Opus.
- **Showcase:** 61 banks, 61 written, 0 failed (43 first try, 18 after retry); $3.94; outcomes 25 caught, 8 missed, 5 false alarms, 23 on the watchlist. Trimmed to the latest watchlist's top 20 to control cost.
- **After the test window:** all 4 banks that failed in 2026 were flagged 4 quarters ahead (not part of the reported results; see RESULTS.md and decision 0018). Santa Anna (2025) is a reported miss.
- **Cost:** Claude API about $5.65 for 5a (compare $1.48, showcase $3.94, `ask` tests about $0.20). AWS unchanged.

**Next**
- Whole-branch merge of `phase5a-risk-analyst` (owner's consent), then Phase 5b design.
- Small follow-ups: rename "(first flag)" to make clear it is the first flag in the final four quarters; fix the dry-run estimate constants; the checker residuals listed in decision 0016.

**Open questions**
- Regenerate the other 67 latest-watchlist notes later?
- Should the after-window catches get a fuller write-up?

## 2026-11-14
**Done**
- Vault: `dashboard.md` (Dataview index of decisions, specs, runbooks) and `canary-roadmap.md` (Kanban board); per-device Obsidian state and the Smart Connections cache added to `.gitignore` (PR #5, merged).
- **Repo moved out of iCloud to `~/code/canary`.** iCloud had evicted about 946 repo files (including `pyproject.toml` and `.git` objects) and would not download them again, so pytest could not start; it also left a stale `origin/main` lock and `data 2` / `.venv 2` duplicates. Fresh clone from GitHub, local-only files copied (`data.nosync`, `.env`, `CLAUDE.local.md`, Obsidian plugins, dbt packages), venv rebuilt with identical package versions. The old folder in `~/Documents/Obsidian Vault/canary` is untouched.
- **Phase 4 built** (spec [[specs/2026-11-11-phase4-replay-design]], plan [[plans/2026-11-11-phase4-replay]]): `canary.replay` package (run-risk check, corrected Texas baseline, failure mix, what-if, contributions, misses, false alarms) and CLI. Live run on real data, local only, model folder unchanged (checksums). Decisions [[decisions/0013-run-risk-check]], [[decisions/0014-corrected-texas-baseline]], [[decisions/0015-failure-mix-profiles]]; report [[analysis/phase4-replay]]; dictionary [[replay_outputs]]; runbook, glossary, README updated. 179 pytest pass.
- **Findings.** 515 of 539 training-era failures (96%) had a credit-loss profile; 1 looked like SVB. The model is flat in HTM loss for SVB (0 to 1.5 x equity gives the same score). In the test years 19 of 21 caught failures had the credit-loss profile and 0 of 8 misses did. Run-risk check (post-hoc): SVB flagged 4 quarters ahead (rank 9 of 4,861 at 2022-03-31), but 3 of 29 recall, AUC 0.515, 846 never-failed banks flagged; Signature and First Republic missed. Corrected Texas baseline (post-hoc): 20 of 29, AUC 0.803, so the model's recall edge over a fair baseline is one bank.

**Next**
- Whole-branch review of `phase4-replay`, then merge (owner's consent).
- Open `~/code/canary` as the Obsidian vault; delete the old iCloud copy once nothing is missing.
- Phase 5: AI risk analyst agent.

**Open questions**
- Are the credit-loss cut-offs (noncurrent >= 5%, Texas >= 100%) right? ([[decisions/0015-failure-mix-profiles]])
- Several model misses (e.g. Washington Federal 2017, Enloe 2019, Heartland Tri-State 2023) had clean loan books; were they non-financial failures (e.g. fraud)? Needs cited sources before saying so.
- Should a later model add HTM loss and uninsured share with a different training approach? Any such model must be reported as post-hoc for 2023.

## 2026-11-11 (session 3: README for two readers)
**Done**
- README rewritten in layers (spec: [[specs/2026-11-11-readme-layers-design]]): a plain-English top (what Canary is, the SVB story, what I found, why it missed the 2023 banks, what's next, built with) for a skimming recruiter, then a "Technical detail" part for engineers. Every term glossed on first use.
- New `RESULTS.md` holds the full case-study tables with top signals and the full miss analysis; the README keeps compact per-bank tables. A number check confirmed no figure was lost; all links resolve.
- Phase 4 spec, plan and Task 1 are on branch `phase4-replay` (paused by choice; interrupted Task 2 files are in `git stash`, "phase4 task2 partial").

**Next**
- Merge `readme-layers` (owner's consent). Resume Phase 4 at Task 2 in a few days.

**Open questions**
- None new. (Phase 4's open question on the credit-loss cut-offs is on branch `phase4-replay`.)

## 2026-11-11 (session 2: Phase 4 started, then paused)
**Done**
- Phase 4 spec approved: [[specs/2026-11-11-phase4-replay-design]]. Chosen approach: a post-hoc run-risk check (uninsured share × bond losses ÷ equity, top 2% per quarter, decision 0011's rule), kept separate from the clean Phase 3 test; plus a corrected Texas baseline and error analysis (failure mix, what-if, contributions, misses, false alarms).
- Pre-look (scratch, recorded in spec §5 as the reason the check is post-hoc): SVB ranks 3rd-70th of ~4,800 every quarter 2021-12-31 to 2022-12-31 on run-risk; Signature 23rd at 2021-12-31 then 184th-348th; First Republic ~87th percentile (its losses were on loans, which FDIC data can't see). 1,106 banks had bond losses ≥ 50% of equity at 2022-12-31, so bond losses alone don't single SVB out.
- Plan written: [[plans/2026-11-11-phase4-replay]] (7 tasks). Task 1 done and reviewed (shared synthetic test fixtures moved to `tests/conftest.py`; 142 tests pass).
- Paused by choice during Task 2; work resumes in a few days.

**Next**
- Resume the plan at Task 2 (subagent-driven). Leftover uncommitted Task 2 files from the interrupted run (`src/canary/replay/`, `tests/test_replay_runrisk.py`, edit to `src/canary/model/train.py`) should be reviewed or discarded first.
- Merge Phase 4 branch only after the whole-branch review (owner's consent).
- Tooling: install `uv` (`brew install uv`) so the `aws-mcp` server can start; retry the failed Claude Code auto-update (`claude update`).

**Open questions**
- Are the credit-loss profile cut-offs (noncurrent ≥ 5% or Texas ≥ 100%) the right rules of thumb? (Spec §8.1, Claude's call.)

## 2026-11-11
**Done**
- Phase 3 built (spec: [[specs/2026-11-11-phase3-features-model-design]]): `fct_bank_features` (710,691 rows, 31 features), Athena export, XGBoost training, evaluation, Texas-ratio baseline, case studies ([[decisions/0009-features-and-zero-handling]], [[decisions/0010-label-and-time-split]], [[decisions/0011-watchlist-flag-and-metrics]], [[decisions/0012-feature-export-via-unload]]).
- Live run, test once on 2016-2024 (188,250 rows, 102 positive): AUC 0.902 vs baseline 0.774; recall 21 of 29 vs 19 of 29; median lead time 4 quarters (from report date). False-alarm rate 98.3%, mostly structural (2% watchlist, few failures; about 32x better than random).
- **SVB, Signature and First Republic were not flagged in any quarter.** Signature closest (94.9th percentile at 2022-12-31); SVB fell to the 27th percentile. Verified (read-only contributions check): in SVB's 2022 reports low interest expense, strong Tier 1 capital, a low Texas ratio and a large securities book (each about -0.9 to -1.1) pushed it toward safe; its HTM loss (about 98% of equity) contributed only about -0.16. Among positive training rows the HTM-loss ratio 99th percentile is about 0.17 and only 11 exceed 0.3, so the model never saw large HTM losses before failure. Hypothesis (not proven): training failures were mostly credit-loss failures of 2008-2012. Also: the baseline ranks insolvent banks (negative Texas ratio) as safest, so the 21-vs-19 recall gap is effectively one bank (cert 9956); a corrected baseline goes to Phase 4 as post-hoc. SVB's 2022-09-30 and 2022-12-31 scores are identical despite different HTM ratios (model insensitive there).
- Docs: [[runbooks/model-training]], README results and limitations (uninsured-deposit line corrected, validation-gap caveat added), TOOLS.md, data dictionary quirks. 142 pytest pass; dbt test 24 pass, 5 warn, 0 errors.

**Next**
- Phase 4: SVB / Signature / First Republic replay and error analysis: why they were missed, and what signal would have caught them. Any change made after seeing the 2023 results means 2016-2024 is no longer a clean out-of-sample test, so report such changes separately.
- Merge the Phase 3 branch (owner's consent).

**Open questions**
- Does adding bond-loss and uninsured-deposit signals help without training on 2023 failures, or is a different approach needed? (Phase 4)
- Is a 2% watchlist the right size, given 746 banks that had not failed by the end of 2025 flagged at least once?

## 2026-11-10
**Done**
- Phase 2 warehouse built (spec: [[specs/2026-11-09-phase2-warehouse-design]]).
- AWS set up and verified: bucket, Athena workgroup, Glue databases, $5/month budget, limited `canary-dev` user ([[runbooks/aws-setup]], [[decisions/0008-aws-setup-and-cost-guardrails]]).
- Dates re-stored as Parquet `date32` so Athena reads them ([[decisions/0007-dates-stored-as-date32]]); uploaded 103 raw files to S3.
- Athena raw tables with hand-written DDL; the quarter list is explicit because date projection found only 1 of 102 quarters ([[decisions/0006-athena-handwritten-ddl-and-dbt]]).
- dbt staging views and two mart tables with data tests: `stg_fdic__financials` 710,691 rows, `stg_fdic__failures` 4,117, `dim_failed_banks` 574, `fct_bank_quarters` 710,691. Tests: 18 pass, 1 expected warning (cert 34264 failed before the first financials quarter).
- Dropped the temporary projection-test table, with owner approval.
- Case-study label check: SVB and Signature at 2022-12-31 and First Republic at 2023-03-31 each have `quarters_until_failure` = 1.
- Docs: four data dictionary files (plus a test that every dbt column is documented), [[decisions/0005-fdic-api-only-no-bulk-call-reports]], [[runbooks/warehouse-refresh]], README, `CLAUDE.md` data sources line.
- Found while writing the dictionary: `FUND` is a numeric code (1 to 5) consistently pairing with `SAVR`; the raw dictionary had described it wrongly. Fixed.
- Final whole-branch review fixes: the uploader now fails loudly on an empty or wrong `--root` (it used to report success with 0 files); both CLIs warn if the AWS profile isn't `canary`; the label check is stricter (no report may be dated after its bank's failure). 100 pytest tests pass (93 unit + 7 data); dbt tests 18 pass, 1 expected warning.
- AWS cost so far: $0.00 (Billing console, 2026-11-10). Recorded in the README.
- Opened PR #2 (`phase2-warehouse` → `main`).

**Next**
- Phase 3: CAMELS-style features, XGBoost, train 2001-2015 / test 2016-2024 (time-based only; `failure_date` and `quarters_until_failure` are labels, never inputs).
- Merge PR #2, then branch Phase 3 off `main`.

**Open questions**
- How to handle the amended-values-only limitation in the SVB replay. Decision 0005 says bulk call reports probably would not fix it; still open.
- How to treat 0 as "not reported" vs a real zero (Phase 3).
- Resolved: store dates as timestamps or a date type? Dates are `date32`, see [[decisions/0007-dates-stored-as-date32]].

## 2026-11-09
**Done**
- Installed Homebrew and the GitHub CLI (`gh`); confirmed Obsidian is installed.
- Initialized git in the vault folder, added `.gitignore` (Python, `.env`, `data/`, Obsidian workspace files). See [[decisions/0001-git-repo-and-gitignore]].
- First commit; pushed to public GitHub repo `vfabuluje/Canary`.
- Moved "About me" out of `CLAUDE.md` into gitignored `CLAUDE.local.md` so personal details stay off GitHub.

- Built and tested the Phase 1 FDIC pull (spec: [[specs/2026-11-09-phase1-fdic-ingestion-design]]). Full pull: 710,691 financial rows over 102 quarters, 4,117 failure rows, 172 MB, 6 min 47 s. 62 tests passing (55 unit + 7 data checks).
- Built with subagent-driven development: one implementer + one reviewer per task, then a whole-branch review. Reviews caught 4 wrong banking definitions in the data dictionary (ROA/NIM annualized, $100K insurance limit pre-2008, past-due excludes nonaccrual, FHLB isn't emergency funding) and 2 error-handling gaps (an empty API answer could overwrite good data; dropped connections weren't retried). All fixed.
- Wrote decisions [[decisions/0002-parquet-partitioned-by-quarter]], [[decisions/0003-curated-45-financial-fields]], [[decisions/0004-store-raw-values-unchanged]], the runbook [[runbooks/fdic-ingestion]], the README, and filled in data dictionary row counts.

**Next**
- Merge and push the Phase 1 branch (owner's consent).
- Phase 2: call report pipeline to S3/Athena, dbt models and data tests.

**Open questions**
- How to handle the amended-values-only limitation in the SVB replay (FFIEC call reports may help; to check in Phase 2).
- How to treat 0 as "not reported" vs a real zero (Phase 3).
- Store dates as Parquet timestamps (now) or convert to a date type for Athena? See [[decisions/0002-parquet-partitioned-by-quarter]] Phase 2 notes.
