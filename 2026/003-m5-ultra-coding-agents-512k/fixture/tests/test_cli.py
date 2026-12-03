from importlib import import_module

from waypoint.cli import main


def test_output_and_handlers(capsys):
    for name in ("scan", "lookup"):
        import_module(f"waypoint.commands.{name}")
    assert main(["scan", "--warehouse", "west"]) == 0
    assert capsys.readouterr().out == '{"items": [], "limit": 20, "warehouse": "west"}\n'
    assert main(["lookup", "missing"]) == 4
    assert capsys.readouterr().out == '{"error": "not_found", "item": "missing"}\n'
