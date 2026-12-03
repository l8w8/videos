from .storage import Store


def read(store: Store, tenant: str, key: str = "cursor"):
    with store.open(tenant, "integrations", key) as value:
        return b"" if value is None else value
