from collections import defaultdict
from decimal import Decimal

from .timestamps import parse_timestamp


def settle(events, zone):
    totals = defaultdict(float)
    for event in events:
        stamp = parse_timestamp(event["captured_at"], zone)
        totals[(event["tenant"], stamp.date())] += float(event["amount"])
    return {key: Decimal(str(round(total, 2))) for key, total in totals.items()}
