# Digital Clock API – Postman Test Report

## 1. Overview

This report documents the manual API testing performed on the Digital Clock API using Postman.

## 2. Testing Tool

- **Tool:** Postman
- **Testing Type:** Manual API Testing
- **HTTP Method:** GET
- **Base URL:** `http://127.0.0.1:8002`

## 3. API Endpoints Tested

| Test ID | Endpoint | Description | Result |
|---|---|---|---|
| CLK-001 | `/api/clock/current` | Retrieves current date and time | PASS |
| CLK-002 | `/api/clock/timezone` | Retrieves current time for the requested timezone | PASS |
| CLK-003 | `/api/clock/format/12h` | Retrieves time in 12-hour format | PASS |
| CLK-004 | `/api/clock/format/24h` | Retrieves time in 24-hour format | PASS |

## 4. Test Environment

- **Server:** Local development server
- **Port:** 8002
- **Timezone Used:** Asia/Kolkata
- **Response Format:** JSON
- **Expected HTTP Status:** 200 OK

## 5. Test Execution Summary

| Metric | Result |
|---|---:|
| Total Endpoints Tested | 4 |
| Total Assertions | 12 |
| Passed Assertions | 12 |
| Failed Assertions | 0 |
| Overall Result | PASS |

## 6. Endpoint Verification

### CLK-001: Current Date and Time

Verified the current date, time, timezone, datetime, and day fields.

**Result:** PASS

### CLK-002: Current Time by Timezone

Verified that the API returns the current time for the requested timezone.

**Result:** PASS

### CLK-003: 12-Hour Time Format

Verified that the API returns time in 12-hour format with AM/PM.

**Result:** PASS

### CLK-004: 24-Hour Time Format

Verified that the API returns time in 24-hour format.

**Result:** PASS

## 7. Conclusion

All four Digital Clock API endpoints were successfully tested using Postman. All 12 assertions passed, and no failed assertions were reported.