import pytest

from waypoint.cli import main


@pytest.mark.parametrize("argv,code,stdout,stderr", [
    (["scan", "--warehouse", "east", "--limit", "0"], 3, "", "limit must be positive\n"),
    (["lookup", "retired", "--include-retired"], 0, '{"item": "retired", "state": "retired"}\n', ""),
    (["lookup", "retired"], 4, '{"error": "not_found", "item": "retired"}\n', ""),
    (["--pretty", "lookup", "active"], 0, '{\n  "item": "active",\n  "state": "active"\n}\n', ""),
])
def test_cli_byte_contract(capsys, argv, code, stdout, stderr):
    assert main(argv) == code
    assert capsys.readouterr() == (stdout, stderr)


@pytest.mark.parametrize("command,args", [
    ("scan", ["--warehouse", "east"]),
    ("lookup", ["available"]),
])
def test_registration_and_handling_are_owned_by_subcommands(command, args, monkeypatch):
    import argparse
    import sys

    expected = f"waypoint.commands.{command}"
    owner = []
    calls = set()
    add_argument = argparse.ArgumentParser.add_argument

    def record_registration(parser, *names, **options):
        if "--warehouse" in names or "--include-retired" in names:
            owner.append(sys._getframe(1).f_globals.get("__name__"))
        return add_argument(parser, *names, **options)

    def record_call(frame, event, _):
        if event == "call" and frame.f_globals.get("__name__") == expected:
            if frame.f_code.co_name != "<module>":
                calls.add(frame.f_code.co_name)

    monkeypatch.setattr(argparse.ArgumentParser, "add_argument", record_registration)
    previous = sys.getprofile()
    try:
        sys.setprofile(record_call)
        assert main([command, *args]) == 0
    finally:
        sys.setprofile(previous)
    assert expected in owner and len(calls) >= 2
