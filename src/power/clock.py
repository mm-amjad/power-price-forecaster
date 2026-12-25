from datetime import UTC, date, datetime, timedelta
from zoneinfo import ZoneInfo


def half_hours_in_day(day: date) -> int:
    """Return the number of half hours in a UK calendar day."""
    zone = ZoneInfo("Europe/London")
    curr_day = datetime.combine(day, datetime.min.time(), tzinfo=zone)
    next_day = curr_day + timedelta(days=1)

    curr_day = curr_day.astimezone(UTC)
    next_day = next_day.astimezone(UTC)

    half_hours_in_day = (next_day - curr_day).total_seconds() / 1800
    return int(half_hours_in_day)