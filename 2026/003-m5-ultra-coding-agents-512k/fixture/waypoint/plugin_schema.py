from dataclasses import dataclass


@dataclass(frozen=True)
class Plugin:
    name: str
    target: str


def parse_manifest(manifest):
    return Plugin(manifest["name"], manifest["target"])
