import asyncio

from waypoint.webhook_cli import policy_from_args
from waypoint.webhook_worker import deliver


def test_batches_and_spaces_send_starts():
    policy = policy_from_args(["--endpoint", "mock", "--batch-size", "2", "--min-interval", "3"])

    async def run():
        now, sent = 0, []

        async def send(endpoint, batch):
            nonlocal now
            sent.append((now, endpoint, list(batch)))
            now += 1

        async def sleep(delay):
            nonlocal now
            now += delay

        assert await deliver(list(range(5)), policy, send, lambda: now, sleep) == 5
        assert sent == [(0, "mock", [0, 1]), (3, "mock", [2, 3]), (6, "mock", [4])]

    asyncio.run(run())
