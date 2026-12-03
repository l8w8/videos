from .storage import Store


def read(store: Store, tenant: str, key: str = "snapshot"):
    with store.open(tenant, "catalog", key) as value:
        return b"" if value is None else value
