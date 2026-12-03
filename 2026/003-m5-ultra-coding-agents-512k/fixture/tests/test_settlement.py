from waypoint.export import export_csv
from waypoint.ledger import settle


def test_local_time_and_decimal_export():
    events = [
        {"tenant": "blue", "captured_at": "2026-11-01T23:45:00", "amount": "1.005"},
        {"tenant": "blue", "captured_at": "2026-11-02T08:30:00+00:00", "amount": "2.005"},
    ]
    assert export_csv(settle(events, "America/Los_Angeles")) == (
        "tenant,local_day,amount\nblue,2026-11-01,1.00\nblue,2026-11-02,2.00\n"
    )
