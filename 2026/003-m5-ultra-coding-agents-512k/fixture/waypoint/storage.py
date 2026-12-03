from contextlib import contextmanager
from dataclasses import dataclass, field


@dataclass
class Store:
    objects: dict[tuple[str, str, str], bytes] = field(default_factory=dict)
    active: int = 0

    @contextmanager
    def open(self, tenant, bucket, key):
        self.active += 1
        try:
            yield self.objects.get((tenant, bucket, key))
        finally:
            self.active -= 1
