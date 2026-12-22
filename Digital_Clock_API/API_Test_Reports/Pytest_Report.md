# Digital Clock API – Pytest Report

## 1. Overview

This report documents the automated testing performed on the Digital Clock API using Pytest.

## 2. Testing Framework

- **Framework:** Pytest
- **API Testing:** FastAPI TestClient
- **HTTP Client:** HTTPX
- **Programming Language:** Python

## 3. Test Files

| Test File | Description | Test Cases |
|---|---|---:|
| test_services.py | Tests business logic and time-related services | 6 |
| test_clock.py | Tests API endpoints and HTTP responses | 5 |
| **Total** | | **11** |

## 4. Test Execution Results

| Metric | Result |
|---|---:|
| Total Tests | 11 |
| Passed | 11 |
| Failed | 0 |
| Errors | 0 |
| Warnings | 1 |
| Execution Time | 0.44 seconds |

**Overall Result: PASSED**

## 5. Test Coverage

The automated tests verified:

1. Current date and time retrieval.
2. Current time retrieval.
3. Current date retrieval.
4. Timezone information retrieval.
5. 12-hour and 24-hour time formats.
6. Invalid timezone handling.
7. API endpoint responses.
8. HTTP status codes.
9. Response data validation.

## 6. Warning Details

One Starlette deprecation warning was reported regarding the use of HTTPX with Starlette TestClient.

This warning did not affect test execution. All 11 tests passed successfully.

## 7. Conclusion

The Digital Clock API successfully passed all 11 automated test cases. No failures or errors were reported. The API's core functionality and invalid timezone handling were verified.