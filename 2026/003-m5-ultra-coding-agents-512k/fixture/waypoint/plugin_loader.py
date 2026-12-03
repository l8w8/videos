import json

from .plugin_schema import parse_manifest


def load_plugins(paths, registry):
    for path in paths:
        plugin = parse_manifest(json.loads(path.read_text(encoding="utf-8")))
        registry.register(plugin)
    return list(registry.plugins.values())
