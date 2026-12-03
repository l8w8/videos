import asyncio

import pytest

from waypoint.dispatch import dispatch
from waypoint.events import Event
from waypoint.receipts import Receipts


def test_cancel_and_reuse_reservation():
    async def run():
        event = Event("blue", "invoice", "payload")
        receipts = Receipts()
        entered = asyncio.Event()

        async def blocking(_):
            entered.set()
            await asyncio.Event().wait()

        async def finish(_):
            pass

        async def sleep(_):
            pytest.fail("unexpected retry delay")

        inflight = asyncio.create_task(dispatch(event, receipts, blocking, sleep))
        await entered.wait()
        assert not await dispatch(event, receipts, finish, sleep)
        inflight.cancel()
        with pytest.raises(asyncio.CancelledError):
            await inflight
        assert await dispatch(event, receipts, finish, sleep)
        assert await dispatch(Event("red", "invoice", "payload"), receipts, finish, sleep)

    asyncio.run(asyncio.wait_for(run(), timeout=3))
