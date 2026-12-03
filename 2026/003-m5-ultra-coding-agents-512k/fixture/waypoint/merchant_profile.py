from .storage import Store


def read(store: Store, tenant: str, key: str = "profile"):
    with store.open(tenant, "merchants", key) as value:
        return b"" if value is None else value
