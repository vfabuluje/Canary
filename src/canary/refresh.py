"""The two decisions in the quarterly refresh (infra/quarterly_refresh.sh): is it due, and is the result sane.

python -m canary.refresh due     exit 0 = the FDIC has a newer quarter that is nearly all in, 3 = not yet
python -m canary.refresh verify --old dashboard/data --new <export>     exit 1 = do not publish
"""
import argparse
import json
from datetime import date
from pathlib import Path

import pandas as pd

from canary.fdic_client import FDICAPIError, FDICClient
from canary.ingest_financials import latest_report_date

NOT_DUE = 3
MIN_FILED = 0.97  # share of last quarter's banks that must have filed (a normal quarter loses under 1%)


def count_filed(client: FDICClient, quarter: date) -> int:
    page = client.get_page("financials", {"filters": f"REPDTE:{quarter:%Y%m%d}", "fields": "CERT", "limit": 1})
    return int(page["meta"]["total"])


def due(client: FDICClient, shown: date) -> tuple[bool, str]:
    """`shown` is the newest quarter on the dashboard."""
    newest = latest_report_date(client)
    if newest <= shown:
        return False, f"up to date: the dashboard shows {shown}, the FDIC's newest is {newest}"
    before = (pd.Timestamp(newest) - pd.offsets.QuarterEnd(1)).date()
    filed, usual = count_filed(client, newest), count_filed(client, before)
    if filed < MIN_FILED * usual:
        return False, f"{newest} is still coming in: {filed:,} banks filed, {usual:,} the quarter before"
    return True, f"{newest} is ready: {filed:,} banks filed"


def problems(old: Path, new: Path) -> list[str]:
    """Reasons not to publish `new` over `old`; empty when it looks right."""
    out = []
    a, b = (pd.read_parquet(d / "banks.parquet") for d in (old, new))
    qa, qb = a["latest_report_date"].max(), b["latest_report_date"].max()
    if qb <= qa:
        out.append(f"no newer quarter ({qa.date()} to {qb.date()})")
    if set(a["cert"]) - set(b["cert"]):
        out.append("banks disappeared from the search list")
    prev, cur = a[a["latest_report_date"] == qa], b[b["latest_report_date"] == qb]
    if len(cur) < MIN_FILED * len(prev):
        out.append(f"only {len(cur):,} banks ranked, {len(prev):,} before")
    share = float((cur["latest_flagged"] == True).sum()) / max(len(cur), 1)  # noqa: E712 (nullable bool)
    if not 0.015 <= share <= 0.025:
        out.append(f"{share:.1%} of banks flagged, expected about 2%")
    both = prev.merge(cur, on="cert")
    agree = both["latest_rank_x"].astype(float).corr(both["latest_rank_y"].astype(float), method="spearman")
    if not agree >= 0.7:
        out.append(f"ranks barely resemble last quarter's (correlation {agree:.2f})")
    for name in ("metrics.json", "threshold.json", "case_studies.json"):  # 2016-2024 results never move
        if json.loads((old / name).read_text()) != json.loads((new / name).read_text()):
            out.append(f"{name} changed")
    if {p.name for p in (old / "reports").glob("*.json")} != {p.name for p in (new / "reports").glob("*.json")}:
        out.append("the set of written reports changed")
    return out


def main(argv: list[str] | None = None, client: FDICClient | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m canary.refresh")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("due").add_argument("--data", type=Path, default=Path("dashboard/data"))
    ver = sub.add_parser("verify")
    ver.add_argument("--old", type=Path, required=True)
    ver.add_argument("--new", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "verify":
        found = problems(args.old, args.new)
        print("\n".join(f"problem: {p}" for p in found) or "looks right")
        return 1 if found else 0
    shown = pd.read_parquet(args.data / "banks.parquet", columns=["latest_report_date"])["latest_report_date"].max()
    try:
        ready, why = due(client or FDICClient(), shown.date())
    except FDICAPIError as exc:
        print(f"could not ask the FDIC: {exc}")
        return 1
    print(why)
    return 0 if ready else NOT_DUE


if __name__ == "__main__":
    raise SystemExit(main())
