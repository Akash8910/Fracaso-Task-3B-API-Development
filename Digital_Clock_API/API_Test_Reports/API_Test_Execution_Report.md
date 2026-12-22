# Digital Clock API – Test Execution Report

## 1. Introduction

This document describes the test execution process and results for the Digital Clock API.

Testing was performed using Pytest for automated testing and Postman for manual API testing.

## 2. Test Environment

| Component | Details |
|---|---|
| Project | Digital Clock API |
| Language | Python |
| Framework | FastAPI |
| Automated Testing Tool | Pytest |
| Manual Testing Tool | Postman |
| HTTP Client | HTTPX |
| Server URL | `http://127.0.0.1:8002` |
| Testing Timezone | Asia/Kolkata |

## 3. Test Execution Process

### Step 1: Start the API Server

The FastAPI application was started using Uvicorn on port 8002.

### Step 2: Automated Testing

Pytest was used to execute the test cases available in the `tests/` directory.

Command executed:

```bash
python -m pytest tests/ -v --tb=short
```

JUnit XML and execution log reports were generated.

### Step 3: Manual API Testing

Postman was used to send GET requests to all four API endpoints.

The responses, HTTP status codes, and expected data formats were verified.

## 4. Automated Test Execution Results

| Metric | Result |
|---|---:|
| Total Test Cases | 11 |
| Passed | 11 |
| Failed | 0 |
| Errors | 0 |
| Warnings | 1 |
| Execution Time | 0.44 seconds |

**Status: PASSED**

## 5. Manual Test Execution Results

| Test ID | Endpoint | Result |
|---|---|---|
| CLK-001 | `/api/clock/current` | PASS |
| CLK-002 | `/api/clock/timezone` | PASS |
| CLK-003 | `/api/clock/format/12h` | PASS |
| CLK-004 | `/api/clock/format/24h` | PASS |

- Total endpoints tested: 4
- Total assertions: 12
- Passed assertions: 12
- Failed assertions: 0

**Status: PASSED**

## 6. Test Reports Generated

The following reports were generated and stored in the `API_Test_Reports/` directory:

1. `digital_clock_test_results.xml` – JUnit XML test results.
2. `digital_clock_test_execution.txt` – Detailed automated test execution log.
3. `Pytest_Report.md` – Automated testing report.
4. `Postman_Test_Report.md` – Manual API testing report.
5. `API_Test_Summary.md` – Consolidated testing summary.
6. `API_Test_Execution_Report.md` – Test execution documentation.

## 7. Conclusion

The Digital Clock API completed the planned automated and manual testing activities successfully.

All 11 automated tests and all 12 Postman assertions passed. No failures or errors were reported.

One deprecation warning was observed during automated testing. It did not affect the test results.