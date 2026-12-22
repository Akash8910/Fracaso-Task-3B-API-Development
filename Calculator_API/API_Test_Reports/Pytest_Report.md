# Pytest Execution Report – Calculator API

## 1. Overview
Automated testing was performed on the Calculator REST API using Pytest.

## 2. Testing Environment
- Framework: Pytest
- Programming Language: Python
- API Framework: FastAPI
- Test Client: FastAPI TestClient
- Test Directory: `tests/`

## 3. Test Execution
Command:
```bash
python -m pytest tests/ -v --tb=short
```

## 4. Test Results

| Metric | Result |
|---|---:|
| Total Tests | 41 |
| Passed | 41 |
| Failed | 0 |
| Warnings | 1 |
| Execution Time | 0.22 seconds |

## 5. Result
All 41 automated tests passed successfully. One deprecation warning was reported during execution. No test failures occurred.

## 6. Test Report Files
- `calculator_test_results.xml` – JUnit XML test report.
- `calculator_test_execution.txt` – Detailed terminal execution output.
