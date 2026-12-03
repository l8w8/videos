from .storage import Store


def read(store: Store, tenant: str, key: str = "invoice"):
    with store.open(tenant, "billing", key) as value:
        return b"" if value is None else value
