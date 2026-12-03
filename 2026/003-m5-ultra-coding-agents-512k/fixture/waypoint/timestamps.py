from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def parse_timestamp(value: str, zone: str) -> datetime:
    stamp = datetime.fromisoformat(value)
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)
    return stamp.astimezone(ZoneInfo(zone))
