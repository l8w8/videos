from .backoff import TemporaryDeliveryError, delays


async def dispatch(event, receipts, send, sleep, *, attempts=4, base=0.25, ceiling=1.0):
    if not receipts.claim(event.key):
        return False
    for delay in (*delays(attempts, base, ceiling), None):
        try:
            await send(event)
            return True
        except TemporaryDeliveryError:
            if delay is None:
                raise
            await sleep(delay)
