from .storage import Store


def read(store: Store, tenant: str, key: str = "checkpoint"):
    with store.open(tenant, "events", key) as value:
        return b"" if value is None else value
