import asyncio

import pytest

from waypoint.backoff import TemporaryDeliveryError
from waypoint.dispatch import dispatch
from waypoint.events import Event
from waypoint.receipts import Receipts


def test_exhaustion_releases_claim():
    async def run():
        event, receipts, waits = Event("blue", "a", "sample"), Receipts(), []

        async def unavailable(_):
            raise TemporaryDeliveryError()

        async def available(_):
            pass

        async def sleep(delay):
            waits.append(delay)

        with pytest.raises(TemporaryDeliveryError):
            await dispatch(event, receipts, unavailable, sleep, attempts=3)
        assert waits == [0.25, 0.5]
        assert await dispatch(event, receipts, available, sleep)
        assert not await dispatch(event, receipts, available, sleep)

    asyncio.run(run())
