import json

import pytest

from waypoint.plugin_errors import PluginError
from waypoint.plugin_loader import load_plugins
from waypoint.plugin_registry import Registry


def test_version_two_and_invalid_manifest_are_atomic(tmp_path):
    registry = Registry()
    first = tmp_path / "first.json"
    bad = tmp_path / "bad.json"
    first.write_text(json.dumps({"version": 2, "name": "scan", "entry": {
        "module": "waypoint.scan", "function": "run",
    }}))
    bad.write_text('{"version":1,"name":"other","target":"scan:run","extra":true}')
    with pytest.raises(PluginError) as error:
        load_plugins([first, bad], registry)
    assert str(error.value.path) == str(bad)
    assert error.value.field == "extra"
    assert error.value.code == "unknown"
    assert not registry.plugins
    assert load_plugins([first], registry)[0].target == "waypoint.scan:run"
