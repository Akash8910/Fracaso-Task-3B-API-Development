
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def get_current_datetime(timezone: str = "UTC") -> dict:
    """Return current date and time for the requested timezone."""
    try:
        now = datetime.now(ZoneInfo(timezone))
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError("Invalid timezone")

    return {
        "timezone": timezone,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "datetime": now.isoformat(),
        "day": now.strftime("%A"),
    }


def get_current_time(timezone: str = "UTC") -> dict:
    """Return current time."""
    data = get_current_datetime(timezone)
    return {
        "timezone": data["timezone"],
        "time": data["time"],
    }


def get_current_date(timezone: str = "UTC") -> dict:
    """Return current date."""
    data = get_current_datetime(timezone)
    return {
        "timezone": data["timezone"],
        "date": data["date"],
        "day": data["day"],
    }


def get_timezone_info(timezone: str = "UTC") -> dict:
    """Return timezone information."""
    try:
        now = datetime.now(ZoneInfo(timezone))
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError("Invalid timezone")

    return {
        "timezone": timezone,
        "utc_offset": now.strftime("%z"),
        "timezone_name": now.tzname(),
    }


def get_time_formats(timezone: str = "UTC") -> dict:
    """Return time in 12-hour and 24-hour formats."""
    data = get_current_datetime(timezone)
    now = datetime.fromisoformat(data["datetime"])

    return {
        "timezone": timezone,
        "time_12_hour": now.strftime("%I:%M:%S %p"),
        "time_24_hour": now.strftime("%H:%M:%S"),
    }
