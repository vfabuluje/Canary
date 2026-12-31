"""A tiny but real `dashboard/data` folder for app tests, sliced from the committed export.

Every value comes from the real export, so tests that check figures against it keep holding:
the three case studies as exported, the seven watchlist sizes, the headline metrics, and these banks:
SVB, Signature and First Republic (written reports), Union Trust (stopped reporting in 2007, never
scored), Auburnbank (latest score after the test period) and Merchants Bank of Alabama (scored,
no written report).
"""

import json
import shutil
from pathlib import Path

import pandas as pd

REAL_DATA = Path(__file__).resolve().parents[1] / "dashboard" / "data"
FIXTURE_CERTS = [24735, 57053, 59017, 9, 35, 46]
REPORT_CERTS = [24735, 57053, 59017]


def write_fixture_data(root: Path) -> Path:
    """Write the fixture folder under `root` and return its path (point CANARY_DASHBOARD_DATA at it)."""
    out = Path(root) / "dashboard-data"
    (out / "reports").mkdir(parents=True, exist_ok=True)
    for name in ("banks", "scores_history", "concentration"):
        frame = pd.read_parquet(REAL_DATA / f"{name}.parquet")
        frame[frame["cert"].isin(FIXTURE_CERTS)].reset_index(drop=True).to_parquet(out / f"{name}.parquet")
    for name in ("metrics.json", "threshold.json", "case_studies.json"):
        shutil.copyfile(REAL_DATA / name, out / name)
    for cert in REPORT_CERTS:
        shutil.copyfile(REAL_DATA / "reports" / f"{cert}.json", out / "reports" / f"{cert}.json")
    return out


def set_metric(data: Path, key: str, value) -> None:
    """Change one headline figure in the fixture's metrics.json."""
    path = data / "metrics.json"
    metrics = json.loads(path.read_text())
    metrics[key] = value
    path.write_text(json.dumps(metrics))


def write_q2_2026_texas(root: Path) -> Path:
    """The real export wound back to Q2 2026 as first published, when one Texas bank (Transpecos, #6 of 4,313) was
    on the watchlist. For tests that quote those numbers, so a new quarter or a revised filing doesn't break them."""
    q2, transpecos = pd.Timestamp("2026-06-30"), 11178
    for p in REAL_DATA.iterdir():
        if p.name not in ("banks.parquet", "scores_history.parquet"):
            (root / p.name).symlink_to(p.resolve())
    h = pd.read_parquet(REAL_DATA / "scores_history.parquet")
    b = pd.read_parquet(REAL_DATA / "banks.parquet")
    h = h[h["report_date"] <= q2].copy()
    texas = set(b.loc[b["state"] == "TX", "cert"])
    now = h["report_date"] == q2
    h.loc[now, "n_banks"] = 4313
    h.loc[now & h["cert"].isin(texas), "flagged"] = False
    h.loc[now & (h["cert"] == transpecos), ["rank", "flagged"]] = [6, True]
    b.loc[b["latest_report_date"] >= q2, ["latest_report_date", "latest_n"]] = [q2, 4313]
    b.loc[b["state"] == "TX", "latest_flagged"] = False
    b.loc[b["cert"] == transpecos, ["latest_rank", "latest_flagged"]] = [6, True]
    h.to_parquet(root / "scores_history.parquet", index=False)
    b.to_parquet(root / "banks.parquet", index=False)
    return root
