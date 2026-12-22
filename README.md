# FRACASO – Task 3.b: API Development, Architecture and Testing

## 1. Project Overview

This project focuses on understanding REST API development, backend architecture, API implementation, and software testing.

As part of Task 3.b, two REST API applications were developed using Python and FastAPI:

1. **Calculator API** – Performs mathematical operations through HTTP endpoints.
2. **Digital Clock API** – Provides current date, time, timezone-based time retrieval, and different time formats.

Both applications follow a modular backend structure and were tested using automated and manual testing approaches.

## 2. Objectives

- Understand REST API concepts and architecture.
- Develop RESTful APIs using Python and FastAPI.
- Implement HTTP endpoints for different functionalities.
- Understand request handling and JSON responses.
- Organize backend applications using modular architecture.
- Perform automated testing using Pytest.
- Perform manual API testing using Postman.
- Generate test reports and document testing results.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| Pydantic | Data validation and response models |
| Pytest | Automated testing |
| HTTPX | API testing client |
| Postman | Manual API testing |
| Git | Version control |

## 4. Repository Structure

```text
API-Development/
│
├── Calculator_API/
│   ├── app/
│   ├── tests/
│   ├── Postman_Collection/
│   ├── API_Test_Reports/
│   ├── requirements.txt
│   └── README.md
│
├── Digital_Clock_API/
│   ├── app/
│   │   ├── routers/
│   │   ├── main.py
│   │   ├── schemas.py
│   │   └── services.py
│   ├── tests/
│   ├── API_Test_Reports/
│   ├── requirements.txt
│   └── README.md
│
└── README.md
```

## 5. Project A – Calculator REST API

### Overview

The Calculator API is a RESTful application developed using Python and FastAPI. It performs mathematical operations through HTTP POST requests and returns structured JSON responses.

### Features

- Addition
- Subtraction
- Multiplication
- Division
- Percentage calculation
- Square root
- Power calculation
- Modulus operation

### API Endpoints

Base URL: `http://127.0.0.1:8001`

| Method | Endpoint | Operation |
|---|---|---|
| POST | `/api/calculator/add` | Addition |
| POST | `/api/calculator/subtract` | Subtraction |
| POST | `/api/calculator/multiply` | Multiplication |
| POST | `/api/calculator/divide` | Division |
| POST | `/api/calculator/percentage` | Percentage |
| POST | `/api/calculator/sqrt` | Square root |
| POST | `/api/calculator/power` | Power |
| POST | `/api/calculator/modulus` | Modulus |

### Testing Results

- Automated tests: 41 passed.
- Failed tests: 0.
- Manual Postman testing: Completed.
- Eight mathematical operations verified.
- Test reports generated.

## 6. Project B – Digital Clock REST API

### Overview

The Digital Clock API is a RESTful application developed using Python and FastAPI. It provides current date, time, timezone-based time retrieval, and different time formats through HTTP GET requests.

### Features

- Retrieve current date and time.
- Retrieve current time for a requested timezone.
- Display time in 12-hour format.
- Display time in 24-hour format.
- Validate timezone inputs.
- Return structured JSON responses.

### API Endpoints

Base URL: `http://127.0.0.1:8002`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/clock/current` | Current date and time |
| GET | `/api/clock/timezone` | Current time for the requested timezone |
| GET | `/api/clock/format/12h` | 12-hour time format |
| GET | `/api/clock/format/24h` | 24-hour time format |
| GET | `/` | API welcome message |
| GET | `/health` | API health check |

### Testing Results

**Automated Testing – Pytest**

- Total tests: 11
- Passed: 11
- Failed: 0
- Errors: 0
- Warnings: 1

**Manual Testing – Postman**

- Endpoints tested: 4
- Assertions passed: 12
- Failed assertions: 0

All four main endpoints were successfully verified.

## 7. API Architecture

Both applications use a modular backend architecture.

The main components are:

| Component | Responsibility |
|---|---|
| Main Application | Initializes the FastAPI application |
| Router | Defines API endpoints and handles HTTP requests |
| Service Layer | Contains application logic and operations |
| Schema Layer | Defines data models and validates responses |
| Test Layer | Verifies application logic and API behavior |

### Request-Response Flow

1. The client sends an HTTP request.
2. FastAPI receives the request through the appropriate endpoint.
3. The router processes the request.
4. The service layer executes the required operation.
5. The application generates a response.
6. FastAPI returns the response in JSON format.

## 8. Testing Approach

Both projects were tested using two approaches.

### A. Automated Testing

Pytest was used to execute predefined test cases and verify application functionality.

Testing included:

- Functional testing
- API response validation
- Input validation
- Error handling
- Service-layer testing

### B. Manual API Testing

Postman was used to send HTTP requests and inspect API responses.

The following were verified:

- HTTP methods
- API endpoints
- Response status codes
- JSON response structure
- Expected output values
- Error responses

## 9. Test Reports and Documentation

Each project contains a separate `API_Test_Reports/` directory.

The reports include:

- API Test Summary
- API Test Execution Report
- Pytest Report
- Postman Test Report
- JUnit XML test results
- Test execution logs

These reports document the testing activities and their outcomes.

## 10. How to Run the Projects

Each project has its own virtual environment and dependencies.

### Calculator API

Navigate to the project:

```bash
cd Calculator_API
```

Activate its virtual environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the server:

```bash
python -m uvicorn app.main:app --reload --port 8001
```

Swagger documentation:

`http://127.0.0.1:8001/docs`

### Digital Clock API

Navigate to the project:

```bash
cd Digital_Clock_API
```

Activate its virtual environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the server:

```bash
python -m uvicorn app.main:app --reload --port 8002
```

Swagger documentation:

`http://127.0.0.1:8002/docs`

## 11. Overall Project Outcome

Through this task, two REST API applications were developed and tested.

| Project | Automated Tests | Failed Tests |
|---|---:|---:|
| Calculator API | 41 passed | 0 |
| Digital Clock API | 11 passed | 0 |
| **Total** | **52 passed** | **0** |

The Digital Clock API reported one deprecation warning, which did not affect test execution.

## 12. Learning Outcomes

- Understanding REST API architecture.
- Developing APIs using FastAPI.
- Working with HTTP methods and status codes.
- Handling JSON requests and responses.
- Implementing modular backend architecture.
- Validating inputs and handling errors.
- Writing automated tests using Pytest.
- Performing manual API testing using Postman.
- Generating and maintaining test reports.

## 13. Conclusion

Task 3.b provided practical experience in backend API development, application architecture, and software testing.

Two functional REST API applications were developed: Calculator API and Digital Clock API.

Both projects successfully completed their documented automated and manual testing activities. The implementation and test reports demonstrate practical understanding of API development, testing, and documentation.