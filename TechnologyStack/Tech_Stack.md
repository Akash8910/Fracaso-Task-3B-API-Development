# Technology Stack

## 1. Introduction

A technology stack is a combination of programming languages, frameworks, tools, and technologies used to develop, test, document, and maintain an application.

For API development, each technology has a specific responsibility, from writing backend logic to testing API endpoints and managing source code.

## 2. Technologies Used

The following technologies are considered for the API Development task.

| Layer | Technology | Purpose |
|---|---|---|
| Backend Language | Python | Implements application logic and API functionality. |
| API Framework | FastAPI / Flask | Creates REST API endpoints and handles HTTP requests and responses. |
| Data Format | JSON | Transfers structured data between the client and server. |
| API Testing | Postman | Tests API endpoints with different requests and inputs. |
| API Documentation | Swagger / OpenAPI | Documents API endpoints, request parameters, responses, and status codes. |
| Version Control | Git and GitHub | Tracks code changes and stores the project repository. |

## 3. Backend Language – Python

Python is a high-level, general-purpose programming language known for its readable syntax and extensive libraries.

**Why Python?**
- Easy to learn and maintain.
- Supports backend application development.
- Provides libraries for mathematical operations and data processing.
- Integrates with frameworks such as FastAPI and Flask.

**Role in this project:** Python is used to implement the business logic for the Calculator API and Digital Clock API.

## 4. API Framework – FastAPI and Flask

FastAPI and Flask are Python frameworks used to build web applications and REST APIs.

### 4.1 FastAPI

FastAPI is a modern Python framework designed for building APIs. It supports automatic request validation, type hints, asynchronous programming, and automatic API documentation.

**Key features:**
- Automatic Swagger UI documentation.
- Request validation using Pydantic.
- Support for asynchronous endpoints.
- Built-in handling of HTTP requests and responses.
- Automatic OpenAPI schema generation.

### 4.2 Flask

Flask is a lightweight Python web framework used to build web applications and REST APIs. It provides flexibility and allows developers to choose additional libraries according to project requirements.

**Key features:**
- Lightweight and flexible.
- Simple routing system.
- Easy to get started.
- Supports extensions for additional functionality.
- Suitable for small and large applications.

### 4.3 FastAPI vs Flask

| Comparison | FastAPI | Flask |
|---|---|---|
| Framework type | Modern API-focused framework | Lightweight web framework |
| Request validation | Built-in through Pydantic | Usually requires additional libraries or manual validation |
| Documentation | Automatic Swagger / OpenAPI | Usually requires additional setup |
| Type hints | Strong integration | Optional |
| Asynchronous support | Built-in support | Supported, with limitations depending on the application |
| Flexibility | Structured API development | Highly flexible |
| Learning curve | Easy with Python and type hints | Simple initial setup |

### 4.4 Selected Framework: FastAPI

For this project, **FastAPI** is selected as the API development framework.

**Reasons for selecting FastAPI:**

1. Automatic API documentation through Swagger UI.
2. Request validation using Pydantic models.
3. Easy integration with Python.
4. Built-in support for HTTP methods and status codes.
5. Suitable for developing and testing REST APIs.
6. Reduces the amount of manual validation code.

Flask is also useful for API development, but FastAPI provides more built-in features that support the requirements of this task.

## 5. Data Format – JSON

JSON stands for JavaScript Object Notation. It is a lightweight data format used to exchange information between clients and servers.

**Why JSON?**
- Easy to read and understand.
- Lightweight and widely supported.
- Represents data using key-value pairs.
- Supported by Python and JavaScript.
- Commonly used in REST APIs.

**Example JSON request:**

```json
{
  "num1": 20,
  "num2": 10
}
```

**Example JSON response:**

```json
{
  "success": true,
  "operation": "addition",
  "num1": 20,
  "num2": 10,
  "result": 30
}
```

In this project, JSON is used to send input values to the Calculator API and receive calculation results. It is also used to represent Digital Clock API responses.

## 6. API Testing – Postman

Postman is an API development and testing tool used to send HTTP requests and inspect server responses.

**Why Postman?**
- Tests GET, POST, PUT, PATCH, and DELETE requests.
- Allows users to provide query parameters, headers, and JSON request bodies.
- Displays response data and HTTP status codes.
- Supports automated tests using JavaScript.
- Allows collections of API requests to be organized and exported.

**Role in this project:**

Postman is used to test all Calculator API and Digital Clock API endpoints.

Testing includes:
- Valid input values.
- Invalid input values.
- Missing parameters.
- Incorrect data types.
- Boundary values.
- Error responses.
- HTTP status codes.

## 7. API Documentation – Swagger / OpenAPI

OpenAPI is a specification used to describe REST APIs in a standard format.

Swagger provides tools for working with OpenAPI specifications. Swagger UI presents API documentation in an interactive interface.

**Why Swagger / OpenAPI?**
- Documents available API endpoints.
- Displays HTTP methods and request parameters.
- Shows request and response formats.
- Describes possible HTTP status codes.
- Allows developers to execute API requests directly through the browser using Swagger UI.

**Role in this project:**

FastAPI automatically generates OpenAPI documentation and provides Swagger UI.

After starting the API server, the documentation can be accessed at:

```text
http://127.0.0.1:8000/docs
```

The raw OpenAPI specification is available at:

```text
http://127.0.0.1:8000/openapi.json
```

## 8. Version Control – Git and GitHub

### Git

Git is a distributed version control system used to track changes in source code.

**Key functions:**
- Tracks code modifications.
- Maintains project history.
- Supports branching and merging.
- Helps developers collaborate.

### GitHub

GitHub is an online platform used to host Git repositories and collaborate on software projects.

**Key functions:**
- Stores project source code online.
- Maintains repository history.
- Supports collaboration.
- Provides README files and project documentation.
- Allows developers to share their work.

**Role in this project:**

Git is used to manage changes locally, and GitHub is used to host the complete API Development project, including source code, documentation, tests, and Postman collections.

## 9. Complete Technology Stack Workflow

The technologies work together throughout the API development process.

1. Python is used to write the backend logic.
2. FastAPI is used to create REST API endpoints.
3. JSON is used to exchange request and response data.
4. Postman is used to test the API endpoints.
5. Swagger / OpenAPI is used to document the APIs.
6. Git and GitHub are used to track changes and maintain the project repository.

## 10. Final Technology Selection

| Component | Selected Technology |
|---|---|
| Backend Language | Python |
| API Framework | FastAPI |
| Data Format | JSON |
| API Testing | Postman |
| API Documentation | Swagger UI / OpenAPI |
| Version Control | Git |
| Code Hosting | GitHub |

## 11. Conclusion

The selected technology stack provides the tools required to develop, test, document, and maintain REST APIs. Python and FastAPI are used for backend development, JSON for data exchange, Postman for API testing, Swagger / OpenAPI for documentation, and GitHub for version control and project hosting.