from .storage import Store


def read(store: Store, tenant: str, key: str = "manifest"):
    with store.open(tenant, "warehouse", key) as value:
        return b"" if value is None else value
