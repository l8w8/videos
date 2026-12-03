from datetime import date
from decimal import Decimal

import pytest

from waypoint.export import export_csv
from waypoint.ledger import settle
from waypoint.timestamps import parse_timestamp


def test_dst_fold_and_gap():
    zone = "America/New_York"
    result = parse_timestamp("2026-11-01T01:30:00", zone)
    assert result.isoformat() == "2026-11-01T01:30:00-04:00"
    with pytest.raises(ValueError):
        parse_timestamp("2026-03-08T02:30:00", zone)


def test_rounds_after_exact_grouping_and_sorts():
    day = date(2026, 1, 1)
    values = [("zebra", "0.006"), ("ant", "-0.004"), ("zebra", "0.006")]
    totals = settle([{"tenant": t, "captured_at": day.isoformat(), "amount": a}
                     for t, a in values], "UTC")
    assert totals == {("zebra", day): Decimal("0.01"), ("ant", day): Decimal("0.00")}
    assert export_csv(totals).endswith("ant,2026-01-01,0.00\nzebra,2026-01-01,0.01\n")
