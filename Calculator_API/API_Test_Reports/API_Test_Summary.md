# API Testing Summary – Calculator REST API

## 1. Project Overview
The Calculator REST API is developed using Python and FastAPI. It provides mathematical operations through RESTful endpoints and accepts input in JSON format.

## 2. Testing Objectives
- Verify the functionality of all API endpoints.
- Validate mathematical calculations.
- Check input validation and error handling.
- Verify HTTP response status codes.
- Ensure the API returns the expected JSON responses.

## 3. API Operations Tested

| S.No. | Operation | Endpoint |
|---|---|---|
| 1 | Addition | `/api/calculator/add` |
| 2 | Subtraction | `/api/calculator/subtract` |
| 3 | Multiplication | `/api/calculator/multiply` |
| 4 | Division | `/api/calculator/divide` |
| 5 | Percentage | `/api/calculator/percentage` |
| 6 | Square Root | `/api/calculator/sqrt` |
| 7 | Power | `/api/calculator/power` |
| 8 | Modulus | `/api/calculator/modulus` |

## 4. Testing Tools

| Tool | Purpose |
|---|---|
| Pytest | Automated testing |
| Postman | API request and response testing |
| FastAPI TestClient | Testing API endpoints |
| Python | Programming language |

## 5. Testing Results

### Automated Testing – Pytest

| Metric | Result |
|---|---:|
| Total Tests | 41 |
| Passed | 41 |
| Failed | 0 |
| Warnings | 1 |
| Execution Time | 0.22 seconds |

### Manual API Testing – Postman
- All 8 API operations were tested.
- Core test plan: 15 cases.
- Additional test cases were also executed.
- Response status codes and calculation results were checked.
- Error handling and input validation were tested.

## 6. Overall Result
The automated Pytest suite completed successfully with 41 passed tests and zero failures. Postman testing was also performed across all eight calculator operations.

## 7. Conclusion
The Calculator REST API passed the executed automated and manual functional tests. The testing confirmed the expected behavior for the tested valid inputs, invalid inputs, boundary conditions, and error scenarios.
