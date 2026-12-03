from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    tenant: str
    id: str
    payload: str

    @property
    def key(self) -> tuple[str, str]:
        return self.tenant, self.id
