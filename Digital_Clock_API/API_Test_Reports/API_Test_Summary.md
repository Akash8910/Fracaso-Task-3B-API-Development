# Digital Clock API – Test Summary

## 1. Project Overview

The Digital Clock API is a REST API developed using Python and FastAPI. It provides current date, time, timezone-based time retrieval, and 12-hour and 24-hour time formats.

## 2. Testing Objectives

- Verify that all API endpoints work correctly.
- Validate response data and formats.
- Verify timezone-based date and time retrieval.
- Check invalid timezone handling.
- Ensure the API returns appropriate HTTP status codes.

## 3. Testing Environment

| Component | Details |
|---|---|
| Programming Language | Python |
| Framework | FastAPI |
| Automated Testing | Pytest |
| Manual Testing | Postman |
| API Documentation | Swagger UI |
| Local Server Port | 8002 |
| Timezone Used | Asia/Kolkata |

## 4. Testing Summary

| Testing Type | Total Tests / Assertions | Passed | Failed |
|---|---:|---:|---:|
| Automated Testing (Pytest) | 11 | 11 | 0 |
| Manual Testing (Postman) | 12 assertions | 12 | 0 |

### Overall Results

- All 11 automated tests passed.
- All 12 Postman assertions passed.
- No test failures or errors were reported.
- One Starlette deprecation warning occurred during automated testing.

## 5. API Endpoints Verified

1. GET `/api/clock/current`
2. GET `/api/clock/timezone`
3. GET `/api/clock/format/12h`
4. GET `/api/clock/format/24h`

## 6. Testing Conclusion

The Digital Clock API successfully passed the completed automated and manual testing activities.

All four API endpoints were verified, and the expected responses were received. No test failures or errors were reported.

The project is ready for the next development and testing activities.