import sqlite3

from waypoint.identity import Identity
from waypoint.report_api import handle_list
from waypoint.report_service import ReportService


def test_listing_requires_same_tenant_and_permission(tmp_path):
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE reports (tenant TEXT, state TEXT, name TEXT)")
    connection.execute("INSERT INTO reports VALUES ('blue', 'ready', 'orders.csv')")
    service = ReportService(tmp_path, connection)
    assert handle_list(service, Identity("red", frozenset({"exports:read"})), "blue", {"state": "ready"})[0] == 403
    assert handle_list(service, Identity("blue", frozenset()), "blue", {"state": "ready"})[0] == 403
    assert handle_list(service, Identity("blue", frozenset({"exports:read"})), "blue", {"state": "ready"}) == (
        200, {"reports": [("orders.csv",)]},
    )
