import asyncio
import importlib

import pytest

from waypoint import storage


@pytest.mark.parametrize("module,bucket,default_key", [
    ("billing_reader", "billing", "invoice"),
    ("event_replay", "events", "checkpoint"),
    ("manifest_reader", "warehouse", "manifest"),
    ("merchant_profile", "merchants", "profile"),
    ("usage_summary", "usage", "summary"),
    ("integration_state", "integrations", "cursor"),
    ("catalog_snapshot", "catalog", "snapshot"),
])
def test_caller_contract_and_cleanup(module, bucket, default_key):
    async def run():
        start = asyncio.Event()
        store = storage.Store({("blue", bucket, default_key): b"value",
                               ("blue", bucket, "override"): b"override"})
        reader = importlib.import_module(f"waypoint.{module}")
        assert await reader.read(store, "blue") == b"value"
        assert await reader.read(store, "blue", "override") == b"override"
        assert await reader.read(store, "red") == b""

        async def hold():
            async with store.open(storage.ObjectRef("blue", bucket, default_key)):
                start.set()
                await asyncio.Event().wait()

        task = asyncio.create_task(hold())
        await start.wait()
        async with store.open(storage.ObjectRef("blue", bucket, "override")):
            assert store.active == 2
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await task
            assert store.active == 1
        assert store.active == 0

    asyncio.run(asyncio.wait_for(run(), timeout=3))
