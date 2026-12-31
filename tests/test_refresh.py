import json
from datetime import date

import pandas as pd
import pytest

from canary import refresh


class Fdic:
    def __init__(self, counts):
        self.counts = counts  # {"20260930": 4284}

    def get_page(self, endpoint, params):
        if "filters" in params:
            return {"meta": {"total": self.counts.get(params["filters"].split(":")[1], 0)}, "data": []}
        return {"meta": {"total": 1}, "data": [{"data": {"REPDTE": max(self.counts)}}]}


@pytest.mark.parametrize("counts, shown, ready", [
    ({"20260630": 4314}, date(2026, 6, 30), False),                    # nothing new
    ({"20260630": 4314, "20260930": 900}, date(2026, 6, 30), False),   # still coming in
    ({"20260630": 4314, "20260930": 4284}, date(2026, 6, 30), True),
    ({"20260930": 4284, "20261231": 4260}, date(2026, 9, 30), True),   # month lengths and year end
    ({"20261231": 4260, "20270331": 4240}, date(2026, 12, 31), True),
])
def test_due(counts, shown, ready):
    assert refresh.due(Fdic(counts), shown)[0] is ready


def _folder(root, quarter, n=1000, flagged=20):
    (root / "reports").mkdir(parents=True)
    (root / "reports" / "1.json").write_text("{}")
    for name in ("metrics.json", "threshold.json", "case_studies.json"):
        (root / name).write_text(json.dumps({"auc": 0.9}))
    pd.DataFrame({"cert": range(n), "latest_report_date": pd.Timestamp(quarter), "latest_rank": range(1, n + 1),
                  "latest_flagged": [i < flagged for i in range(n)]}).to_parquet(root / "banks.parquet")
    return root


def test_verify_accepts_a_normal_quarter_and_names_each_problem(tmp_path):
    old = _folder(tmp_path / "old", "2026-06-30")
    good = _folder(tmp_path / "good", "2026-09-30")
    assert refresh.problems(old, good) == []
    assert any("no newer" in p for p in refresh.problems(old, old))
    (good / "metrics.json").write_text('{"auc": 0.1}')
    (good / "reports" / "1.json").unlink()
    assert len(refresh.problems(old, good)) == 2
    assert any("flagged" in p for p in refresh.problems(old, _folder(tmp_path / "x", "2026-09-30", flagged=200)))
    assert any("ranked" in p for p in refresh.problems(old, _folder(tmp_path / "y", "2026-09-30", n=500, flagged=10)))
