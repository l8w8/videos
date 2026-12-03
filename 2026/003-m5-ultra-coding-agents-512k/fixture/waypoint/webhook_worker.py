async def deliver(events, policy, send, clock, sleep):
    for event in events:
        await send(policy.endpoint, [event])
    return len(events)
