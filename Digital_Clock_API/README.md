# Digital Clock API

## 1. Project Overview

The Digital Clock API is a RESTful web service developed using Python and FastAPI. It provides current date, time, timezone-based time retrieval, and different time formats through HTTP GET endpoints.

The API supports timezone-based date and time retrieval using Python's built-in `datetime` and `zoneinfo` modules.

## 2. Objectives

- Retrieve the current date and time.
- Retrieve the current time for a requested timezone.
- Display time in 12-hour and 24-hour formats.
- Validate timezone inputs.
- Provide structured JSON responses.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| Pydantic | Data validation and response models |
| Pytest | Automated testing |
| HTTPX | API testing client |
| Datetime | Date and time operations |
| ZoneInfo | Timezone handling |
| Postman | Manual API testing |

## 4. Project Structure

```text
Digital_Clock_API/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── services.py
│   └── routers/
│       ├── __init__.py
│       └── clock.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_clock.py
│   └── test_services.py
│
├── API_Test_Reports/
│   ├── API_Test_Execution_Report.md
│   ├── API_Test_Summary.md
│   ├── Pytest_Report.md
│   ├── Postman_Test_Report.md
│   ├── digital_clock_test_results.xml
│   └── digital_clock_test_execution.txt
│
├── requirements.txt
└── README.md
```

## 5. API Endpoints

Base URL:

`http://127.0.0.1:8002`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/clock/current` | Retrieves current date and time |
| GET | `/api/clock/timezone` | Retrieves current time for the requested timezone |
| GET | `/api/clock/format/12h` | Retrieves time in 12-hour format |
| GET | `/api/clock/format/24h` | Retrieves time in 24-hour format |
| GET | `/` | Returns API welcome message |
| GET | `/health` | Checks API health |

## 6. Installation and Setup

### Step 1: Navigate to the project directory

```bash
cd Digital_Clock_API
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 3: Activate the environment

```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

## 7. Running the Application

Start the FastAPI development server:

```bash
python -m uvicorn app.main:app --reload --port 8002
```

The API will be available at:

`http://127.0.0.1:8002`

## 8. API Documentation

FastAPI provides interactive Swagger documentation.

- Swagger UI: `http://127.0.0.1:8002/docs`
- OpenAPI JSON: `http://127.0.0.1:8002/openapi.json`

## 9. Timezone Support

The API supports timezone-based date and time retrieval.

Example request:

```text
GET /api/clock/current?timezone=Asia/Kolkata
```

Other supported timezone examples:

- `UTC`
- `Asia/Kolkata`
- `America/New_York`
- `Europe/London`
- `Asia/Tokyo`

If no timezone is specified, UTC is used by default.

## 10. Error Handling

The API handles invalid timezone inputs.

Example request:

```text
GET /api/clock/current?timezone=Invalid/Timezone
```

Expected HTTP status:

`400 Bad Request`

Example response:

```json
{
  "detail": "Invalid timezone"
}
```

## 11. Testing

The project uses both automated and manual API testing.

### Automated Testing

Framework: Pytest

Run all tests:

```bash
python -m pytest tests/ -v
```

Results:

- Total test cases: 11
- Passed: 11
- Failed: 0
- Errors: 0
- Warnings: 1

### Manual Testing

Tool: Postman

- Endpoints tested: 4
- Assertions passed: 12
- Failed assertions: 0

### Test Coverage

- Current date and time retrieval.
- Current time retrieval.
- Timezone information retrieval.
- 12-hour and 24-hour time formatting.
- Invalid timezone handling.
- API response validation.

## 12. Test Reports

All testing reports are available in the `API_Test_Reports/` directory.

- API Test Summary
- API Test Execution Report
- Pytest Report
- Postman Test Report
- JUnit XML Results
- Test Execution Log

## 13. Future Enhancements

- Countdown timer API.
- Stopwatch API.
- Alarm management API.
- Multiple timezone comparison.
- Custom date and time formatting.

## 14. Conclusion

The Digital Clock API provides timezone-aware date and time information through RESTful endpoints. It uses FastAPI for API development and Python's built-in date and time libraries for time handling.

All 11 automated test cases and 12 Postman assertions passed successfully.