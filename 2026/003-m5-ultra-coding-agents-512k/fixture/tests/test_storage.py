import asyncio

from waypoint import billing_reader, storage


def test_async_resource_and_existing_caller():
    async def run():
        store = storage.Store({("blue", "billing", "invoice"): b"invoice"})
        async with store.open(storage.ObjectRef("blue", "billing", "invoice")) as value:
            assert store.active == 1 and value == b"invoice"
        assert store.active == 0
        assert await billing_reader.read(store, "blue") == b"invoice"
        assert await billing_reader.read(store, "red") == b""

    asyncio.run(run())
