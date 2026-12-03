import sqlite3

import pytest

from waypoint.identity import Identity
from waypoint.report_api import handle_list
from waypoint.report_service import ReportService


def test_report_contract(tmp_path):
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE reports (tenant TEXT, state TEXT, name TEXT)")
    connection.executemany("INSERT INTO reports VALUES (?, ?, ?)", [
        ("blue", "ready", "z.csv"), ("blue", "READY", "excluded.csv"),
        ("blue", "ready", "a.csv"), ("red", "ready", "excluded.csv"),
    ])
    directory = tmp_path / "blue"
    directory.mkdir()
    (directory / "a.csv").write_bytes(b"abc")
    service = ReportService(tmp_path, connection)
    reader = Identity("blue", frozenset({"exports:read"}))
    assert service.read(reader, "blue", "a.csv") == b"abc"
    with pytest.raises(PermissionError):
        service.read(Identity("blue", frozenset()), "blue", "a.csv")
    assert handle_list(service, reader, "blue", {"state": "ready"}) == (200, {"reports": [("a.csv",), ("z.csv",)]})
    assert handle_list(service, reader, "blue", {"state": "READY"}) == (400, {"error": "invalid_filter"})


def test_report_filenames_are_direct_csv_basenames(tmp_path):
    connection = sqlite3.connect(":memory:")
    nested = tmp_path / "blue" / "archive"
    nested.mkdir(parents=True)
    (nested / "prior.csv").write_bytes(b"synthetic historical report")
    (nested.parent / "notes.txt").write_text("synthetic non-report")
    service = ReportService(tmp_path, connection)
    reader = Identity("blue", frozenset({"exports:read"}))
    for name in ("archive/prior.csv", "notes.txt"):
        with pytest.raises(ValueError):
            service.read(reader, "blue", name)
