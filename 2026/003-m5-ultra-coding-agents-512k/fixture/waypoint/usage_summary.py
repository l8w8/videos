from .storage import Store


def read(store: Store, tenant: str, key: str = "summary"):
    with store.open(tenant, "usage", key) as value:
        return b"" if value is None else value
