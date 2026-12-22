
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_current_datetime():
    response = client.get(
        "/api/clock/current",
        params={"timezone": "Asia/Kolkata"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["timezone"] == "Asia/Kolkata"
    assert "date" in data
    assert "time" in data
    assert "datetime" in data
    assert "day" in data


def test_timezone():
    response = client.get(
        "/api/clock/timezone",
        params={"timezone": "Asia/Kolkata"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["timezone"] == "Asia/Kolkata"
    assert "time" in data


def test_12_hour_format():
    response = client.get(
        "/api/clock/format/12h",
        params={"timezone": "Asia/Kolkata"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["timezone"] == "Asia/Kolkata"
    assert "AM" in data["time"] or "PM" in data["time"]


def test_24_hour_format():
    response = client.get(
        "/api/clock/format/24h",
        params={"timezone": "Asia/Kolkata"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["timezone"] == "Asia/Kolkata"
    assert len(data["time"]) == 8


def test_invalid_timezone():
    response = client.get(
        "/api/clock/current",
        params={"timezone": "Invalid/Timezone"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid timezone"
