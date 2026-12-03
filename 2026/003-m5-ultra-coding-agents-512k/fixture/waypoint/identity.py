from dataclasses import dataclass


@dataclass(frozen=True)
class Identity:
    tenant: str
    permissions: frozenset[str]
