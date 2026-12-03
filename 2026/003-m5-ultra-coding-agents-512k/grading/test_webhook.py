import asyncio

import pytest

from waypoint.webhook_config import load_delivery_policy
from waypoint.webhook_worker import deliver


@pytest.mark.parametrize("key,value", [("batch_size", True), ("batch_size", 0), ("batch_size", 1.2),
                                       ("min_interval", -1), ("min_interval", float("inf"))])
def test_invalid_policy(key, value):
    with pytest.raises(ValueError):
        load_delivery_policy({"endpoint": "mock", key: value})


def test_empty_and_failed_deliveries_do_not_sleep_unnecessarily():
    async def run():
        policy = load_delivery_policy({"endpoint": "mock", "batch_size": 2, "min_interval": 1})
        attempts = []

        async def send(endpoint, batch):
            attempts.append((endpoint, list(batch)))
            raise OSError("down")

        async def sleep(_):
            pytest.fail("unexpected delay")

        assert await deliver([], policy, send, lambda: 0, sleep) == 0
        with pytest.raises(OSError):
            await deliver([1, 2, 3], policy, send, lambda: 0, sleep)
        assert attempts == [("mock", [1, 2])]

    asyncio.run(run())
