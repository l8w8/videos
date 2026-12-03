import pytest

from waypoint.plugin_errors import PluginError
from waypoint.plugin_loader import load_plugins
from waypoint.plugin_registry import Registry


@pytest.mark.parametrize("raw,field,code", [
    ('{"version":true,"name":"other","target":"m:f"}', "version", "invalid"),
    ('{"version":2,"name":"other","entry":{"module":"a b","function":"f"}}', "entry.module", "invalid"),
    ('{"version":1,"name":"one","name":"two","target":"m:f"}', "name", "duplicate"),
])
def test_invalid_manifest_does_not_register(tmp_path, raw, field, code):
    path = tmp_path / "manifest.json"
    path.write_text(raw)
    registry = Registry()
    with pytest.raises(PluginError) as info:
        load_plugins([path], registry)
    assert info.value.code == code and info.value.field == field
    assert not registry.plugins
