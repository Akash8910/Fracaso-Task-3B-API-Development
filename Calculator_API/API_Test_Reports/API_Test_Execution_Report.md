# API Test Execution Report – Calculator REST API

## 1. Overview
This report documents the execution of automated and manual tests performed on the Calculator REST API.

## 2. Test Environment

| Component | Details |
|---|---|
| Programming Language | Python |
| API Framework | FastAPI |
| Automated Testing | Pytest |
| Manual Testing | Postman |
| Request Format | JSON |
| HTTP Method | POST |
| Local Server | `http://127.0.0.1:8001` |

## 3. Test Execution – Automated Testing

**Command executed:**
```bash
python -m pytest tests/ -v --tb=short
```

**Results:**

| Metric | Result |
|---|---:|
| Total Tests | 41 |
| Passed | 41 |
| Failed | 0 |
| Warnings | 1 |
| Execution Time | 0.22 seconds |

## 4. Test Execution – Postman

The following API operations were tested:

| Test ID | Operation | Test Coverage |
|---|---|---|
| ADD | Addition | Valid input, missing values, zero, overflow |
| SUB | Subtraction | Valid input, missing values, negative result |
| MUL | Multiplication | Valid input, zero, negative values, overflow |
| DIV | Division | Valid input, division by zero, missing input |
| PER | Percentage | Valid percentage, zero, invalid input |
| SQR | Square Root | Positive input, zero, negative input |
| POW | Power | Positive exponent, zero exponent, negative exponent |
| MOD | Modulus | Valid calculation, negative number, modulus by zero |

## 5. Validation Performed
- Request method and endpoint validation.
- JSON request body validation.
- HTTP status code verification.
- Calculation result verification.
- Error response verification.
- Response time checks.

## 6. Test Execution Artifacts

| File | Description |
|---|---|
| `calculator_test_results.xml` | JUnit XML test results |
| `calculator_test_execution.txt` | Pytest terminal execution log |
| `Calculator_REST_API.postman_collection.json` | Postman collection containing API requests and test scripts |

## 7. Overall Execution Result
The automated test suite completed with 41 passed tests and zero failures. Manual Postman testing covered all eight calculator operations and the planned functional scenarios.

## 8. Conclusion
The Calculator REST API completed the planned automated and manual testing activities. The recorded results indicate that the tested API operations behaved as expected.
