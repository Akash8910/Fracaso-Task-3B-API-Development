
from fastapi import APIRouter, HTTPException, Query

from app import services
from app.schemas import (
    ClockResponse,
    TimeResponse,
    DateResponse,
    TimezoneResponse,
    TimeFormatsResponse,
)

router = APIRouter(prefix="/api/clock", tags=["Digital Clock"])


@router.get("/current", response_model=ClockResponse)
def current_datetime(timezone: str = Query(default="UTC")):
    try:
        return services.get_current_datetime(timezone)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/timezone", response_model=TimeResponse)
def current_time_by_timezone(timezone: str = Query(default="UTC")):
    try:
        return services.get_current_time(timezone)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/format/12h")
def format_12_hour(timezone: str = Query(default="UTC")):
    try:
        data = services.get_time_formats(timezone)
        return {
            "timezone": data["timezone"],
            "time": data["time_12_hour"],
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/format/24h")
def format_24_hour(timezone: str = Query(default="UTC")):
    try:
        data = services.get_time_formats(timezone)
        return {
            "timezone": data["timezone"],
            "time": data["time_24_hour"],
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
