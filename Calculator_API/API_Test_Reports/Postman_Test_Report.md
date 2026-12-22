# Postman API Testing Report – Calculator API

## 1. Overview
Postman was used to perform manual API testing of the Calculator REST API. All eight calculator operations were tested by sending HTTP requests and validating their responses.

## 2. Testing Environment
- API Framework: FastAPI
- Testing Tool: Postman
- HTTP Method: POST
- Data Format: JSON
- Base URL: `http://127.0.0.1:8001`

## 3. API Endpoints Tested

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

## 4. Testing Scenarios
The following scenarios were covered:
- Valid input and correct mathematical results.
- Zero and negative number handling.
- Missing input validation.
- Invalid input handling.
- Division by zero.
- Negative square root validation.
- Negative exponent calculation.
- Modulus by zero.
- HTTP status code validation.
- Response time validation.

## 5. Response Validation
Post-response JavaScript scripts were used to verify:
- HTTP status codes.
- Response success status.
- Operation names.
- Calculation results.
- Error codes and messages.
- Response time.

## 6. Test Execution Summary
All eight calculator API operations were tested using Postman. The core test plan covered 15 main test cases, with additional test cases executed during validation.

## 7. Conclusion
The Calculator REST API was tested successfully using Postman. The tested endpoints returned the expected calculation results and handled the tested invalid inputs and error conditions appropriately.
