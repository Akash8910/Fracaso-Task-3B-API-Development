
import re
import pytest

from app import services


def test_get_current_datetime():
    result = services.get_current_datetime("Asia/Kolkata")

    assert result["timezone"] == "Asia/Kolkata"
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", result["date"])
    assert re.fullmatch(r"\d{2}:\d{2}:\d{2}", result["time"])
    assert result["day"] in [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]


def test_get_current_time():
    result = services.get_current_time("UTC")

    assert result["timezone"] == "UTC"
    assert re.fullmatch(r"\d{2}:\d{2}:\d{2}", result["time"])


def test_get_current_date():
    result = services.get_current_date("UTC")

    assert result["timezone"] == "UTC"
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", result["date"])
    assert result["day"] in [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]


def test_get_timezone_info():
    result = services.get_timezone_info("Asia/Kolkata")

    assert result["timezone"] == "Asia/Kolkata"
    assert result["utc_offset"] == "+0530"
    assert result["timezone_name"] is not None


def test_get_time_formats():
    result = services.get_time_formats("Asia/Kolkata")

    assert result["timezone"] == "Asia/Kolkata"
    assert re.fullmatch(
        r"\d{2}:\d{2}:\d{2} (AM|PM)",
        result["time_12_hour"]
    )
    assert re.fullmatch(
        r"\d{2}:\d{2}:\d{2}",
        result["time_24_hour"]
    )


def test_invalid_timezone():
    with pytest.raises(ValueError, match="Invalid timezone"):
        services.get_current_datetime("Invalid/Timezone")
