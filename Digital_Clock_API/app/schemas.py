
from pydantic import BaseModel


class ClockResponse(BaseModel):
    timezone: str
    date: str
    time: str
    datetime: str
    day: str


class TimeResponse(BaseModel):
    timezone: str
    time: str


class DateResponse(BaseModel):
    timezone: str
    date: str
    day: str


class TimezoneResponse(BaseModel):
    timezone: str
    utc_offset: str
    timezone_name: str | None


class TimeFormatsResponse(BaseModel):
    timezone: str
    time_12_hour: str
    time_24_hour: str

