# API WORKFLOW
## Task 3.b – API Development, Architecture and Testing

**Organization:** Fracaso Smart Tech Pvt. Ltd.  
**Document:** API Workflow  
**Technology Stack:** Python, FastAPI, REST API, JSON, Postman, Swagger, GitHub  
**Purpose:** Understanding the complete workflow involved in planning, developing, executing, testing, documenting and maintaining APIs.

---

# 1. INTRODUCTION TO API WORKFLOW

## 1.1 What is an API Workflow?

An API Workflow is a sequence of steps followed to design, develop, execute, test and maintain an API.

It explains how an API is created, how requests are received and processed, how data is exchanged and how the API is tested to ensure that it works correctly.

In simple terms, API Workflow describes the complete journey of an API from development to practical usage.

For example, consider a Calculator API.

When a user enters two numbers and clicks the Add button:

1. The frontend collects the numbers.
2. The frontend sends an API request.
3. The backend receives the request.
4. The backend validates the input.
5. The business logic performs the addition.
6. The backend generates a response.
7. The frontend displays the result.

This sequence represents the API execution workflow.

## 1.2 Why is API Workflow Important?

A structured API workflow helps developers build APIs systematically.

Its benefits include:

- **Organized Development:** Provides a clear sequence of development activities.
- **Code Quality:** Encourages structured implementation.
- **Error Prevention:** Identifies potential problems during development.
- **Testing:** Ensures that API endpoints work as expected.
- **Maintainability:** Makes APIs easier to understand and modify.
- **Documentation:** Helps developers understand API functionality.
- **Reliability:** Improves the consistency of request and response handling.

---

# 2. API DEVELOPMENT WORKFLOW

API development involves multiple stages, starting from requirement understanding and ending with deployment and maintenance.

The following steps explain the complete API development process.

## 2.1 Step 1 – Requirement Analysis

### What is Requirement Analysis?

Requirement Analysis is the process of understanding what an API needs to do and identifying the functionalities that must be developed.

Before writing code, developers must understand the application's requirements.

### Activities

1. Identify the purpose of the API.
2. Identify the operations required.
3. Identify the input data.
4. Identify the expected output.
5. Identify validation requirements.
6. Identify possible error conditions.
7. Identify security requirements.

### Example: Calculator API

The requirement is to develop a Calculator API that supports:

- Addition.
- Subtraction.
- Multiplication.
- Division.
- Percentage.
- Square root.
- Power.
- Modulus.

Each operation should accept the required input and return the calculated result.

### Example: Digital Clock API

The requirement is to develop a Digital Clock API that provides:

- Current date and time.
- Time for a requested timezone.
- 12-hour time format.
- 24-hour time format.

**Output of this stage:** API requirements and functional specifications.

## 2.2 Step 2 – API Design

### What is API Design?

API Design is the process of defining how clients will communicate with the API.

It involves deciding the endpoints, HTTP methods, request formats, response structures and status codes.

### Activities

1. Define API endpoints.
2. Select appropriate HTTP methods.
3. Define request parameters.
4. Define request headers.
5. Design request body structures.
6. Define response formats.
7. Identify possible error responses.

### Example: Calculator API Design

| Operation | Method | Endpoint |
|---|---|---|
| Addition | POST | `/api/calculator/add` |
| Subtraction | POST | `/api/calculator/subtract` |
| Multiplication | POST | `/api/calculator/multiply` |
| Division | POST | `/api/calculator/divide` |
| Percentage | POST | `/api/calculator/percentage` |
| Square root | POST | `/api/calculator/sqrt` |
| Power | POST | `/api/calculator/power` |
| Modulus | POST | `/api/calculator/modulus` |

### Example Request Design

Endpoint:

`POST /api/calculator/add`

Request body:

```json
{
  "num1": 20,
  "num2": 10
}
```

Expected response:

```json
{
  "success": true,
  "operation": "addition",
  "num1": 20,
  "num2": 10,
  "result": 30
}
```

**Output of this stage:** API endpoint specification and request-response designs.

## 2.3 Step 3 – Technology Selection

### What is Technology Selection?

Technology Selection is the process of choosing the programming language, framework, database and tools required to develop the API.

The selected technologies should satisfy the project requirements.

### Technologies for This Assignment

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | API development framework |
| JSON | Data exchange format |
| Postman | API testing |
| Swagger / OpenAPI | API documentation |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code management |

### Why FastAPI?

FastAPI is a Python framework used to develop APIs.

It provides:

- Automatic API documentation.
- Request validation.
- JSON request and response handling.
- Support for asynchronous programming.
- Type-hint-based development.
- Integration with Python testing tools.

**Output of this stage:** Selected technology stack.

## 2.4 Step 4 – Environment Setup

### What is Environment Setup?

Environment Setup is the process of preparing the development environment and installing the tools and dependencies required for API development.

### Activities

1. Install Python.
2. Create the project directory.
3. Create a virtual environment.
4. Install FastAPI.
5. Install an ASGI server such as Uvicorn.
6. Create the application files.
7. Prepare the development environment.

### Example Commands

Create a project directory:

```bash
mkdir API-Development
cd API-Development
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source venv/bin/activate
```

Install FastAPI and Uvicorn:

```bash
pip install fastapi uvicorn
```

Install testing dependencies:

```bash
pip install pytest httpx
```

Create a requirements file:

```bash
pip freeze > requirements.txt
```

**Output of this stage:** A prepared Python development environment.

## 2.5 Step 5 – API Implementation

### What is API Implementation?

API Implementation is the process of writing the actual code required to develop API endpoints and their functionality.

During this stage, developers implement the controllers, business logic, validation and response handling.

### Activities

1. Create the FastAPI application.
2. Define API routes.
3. Configure HTTP methods.
4. Create request models.
5. Implement business logic.
6. Add input validation.
7. Implement error handling.
8. Generate appropriate responses.

### Example: Calculator API Implementation

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CalculatorInput(BaseModel):
    num1: float
    num2: float

@app.post("/api/calculator/add")
def addition(data: CalculatorInput):

    result = data.num1 + data.num2

    return {
        "success": True,
        "operation": "addition",
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }
```

This example creates a POST endpoint that accepts two numbers and returns their sum.

**Output of this stage:** Working API endpoints.

## 2.6 Step 6 – Run the API Server

### What is an API Server?

An API server is the application server that receives incoming API requests and executes the backend code.

After implementing the API, developers must start the server so that clients can access its endpoints.

### Example Command

```bash
uvicorn app.main:app --reload
```

Here:

- `uvicorn` starts the ASGI server.
- `app.main` identifies the Python module.
- `app` refers to the FastAPI application instance.
- `--reload` automatically restarts the development server when code changes.

The API becomes available locally at:

`http://127.0.0.1:8000`

### Swagger Documentation

FastAPI automatically generates interactive API documentation.

Swagger UI:

`http://127.0.0.1:8000/docs`

ReDoc:

`http://127.0.0.1:8000/redoc`

**Output of this stage:** A running API server accessible through local endpoints.

## 2.7 Step 7 – API Testing

### What is API Testing?

API Testing is the process of verifying whether API endpoints work according to their requirements.

It checks whether requests are processed correctly and whether the expected responses and status codes are returned.

Testing helps identify defects before an API is used by other applications.

### Testing Tools

**Postman:** Used to send API requests and inspect responses.

**Pytest:** Used to execute automated API tests.

**Swagger UI:** Used to explore and execute API endpoints interactively.

### Types of API Testing

**1. Functional Testing**

Checks whether the API performs the required operation correctly.

Example: Verify that addition returns 30 for inputs 20 and 10.

**2. Positive Testing**

Checks whether the API works correctly with valid inputs.

Example: Send two valid numbers to the addition endpoint.

**3. Negative Testing**

Checks whether the API handles invalid inputs correctly.

Example: Send text instead of numbers.

**4. Boundary Value Testing**

Checks how the API behaves with minimum, maximum and boundary values.

Example: Test zero, negative numbers and very large values.

**5. Validation Testing**

Checks whether missing, null, empty or incorrectly formatted data is rejected appropriately.

**6. Error Handling Testing**

Checks whether the API returns the correct error message and status code.

**7. Performance Testing**

Checks how quickly the API responds and how it behaves under different workloads.

**Output of this stage:** API test cases, execution results and defect reports.

## 2.8 Step 8 – API Documentation

### What is API Documentation?

API Documentation explains how an API works and how developers can use its endpoints.

It provides information about the available operations, request formats, response structures and possible errors.

### Common API Documentation Tools

**Swagger UI**

Provides an interactive interface to explore and execute API endpoints.

**OpenAPI**

A standard specification for describing HTTP APIs in a machine-readable format.

**README.md**

Explains project setup, execution instructions and API functionality.

### Information Included in API Documentation

- API description.
- Available endpoints.
- HTTP methods.
- Request parameters.
- Request body.
- Request headers.
- Expected responses.
- HTTP status codes.
- Error responses.
- Authentication requirements.

**Output of this stage:** Complete API documentation.

## 2.9 Step 9 – Deployment

### What is API Deployment?

API Deployment is the process of making a developed API available in an environment where other applications or users can access it.

During development, an API generally runs on a local computer.

After deployment, it can be accessed through a server or hosting platform.

### Deployment Activities

1. Prepare the application for production.
2. Configure environment variables.
3. Install production dependencies.
4. Configure the hosting environment.
5. Start the application server.
6. Configure HTTPS.
7. Verify deployed endpoints.

### Example

Local API:

`http://127.0.0.1:8000/api/calculator/add`

Deployed API:

`https://your-domain.com/api/calculator/add`

The deployed endpoint can be accessed by authorized clients over the network.

**Output of this stage:** A deployed API accessible through its configured URL.

## 2.10 Step 10 – Monitoring and Maintenance

### What is API Monitoring?

API Monitoring is the process of observing API performance, availability, response times and errors.

It helps identify problems that may affect application functionality.

### What is API Maintenance?

API Maintenance involves updating and improving an API after deployment.

It ensures that the API continues to work correctly as application requirements change.

### Common Maintenance Activities

- Fixing defects.
- Improving performance.
- Updating dependencies.
- Improving security.
- Adding new endpoints.
- Updating API documentation.
- Monitoring server errors.
- Maintaining backward compatibility where required.

**Output of this stage:** A stable and maintainable API.

---

# 3. API EXECUTION WORKFLOW

## 3.1 What is API Execution Workflow?

API Execution Workflow explains what happens internally when a client sends a request to an already developed and running API.

It focuses on the actual processing of an API request rather than the development stages.

### Step-by-Step Execution

**Step 1 – Client Sends a Request**

The frontend or Postman sends an HTTP request to an API endpoint.

**Step 2 – Server Receives the Request**

The running backend application receives the incoming request.

**Step 3 – Routing**

The backend identifies the matching endpoint and HTTP method.

**Step 4 – Request Validation**

The application checks the incoming data against the expected types and validation rules.

**Step 5 – Authentication and Authorization**

If the endpoint is protected, the backend verifies identity and permissions.

**Step 6 – Controller Processing**

The controller extracts the required information and calls the relevant service.

**Step 7 – Business Logic Execution**

The service layer executes the required application operation.

**Step 8 – Database Interaction**

If necessary, the backend performs database operations.

**Step 9 – Response Generation**

The backend prepares the response and assigns an appropriate HTTP status code.

**Step 10 – Response Returned**

The server sends the response to the client.

**Step 11 – Client Displays the Result**

The frontend processes the response and displays the result.

### Execution Workflow Diagram

```text
       CLIENT / FRONTEND
               |
               v
        SEND HTTP REQUEST
               |
               v
        API SERVER RECEIVES
               |
               v
             ROUTING
               |
               v
        REQUEST VALIDATION
               |
               v
     AUTHENTICATION / AUTHORIZATION
               |
               v
       BACKEND CONTROLLER
               |
               v
        BUSINESS LOGIC
               |
               v
        DATABASE (IF NEEDED)
               |
               v
       GENERATE RESPONSE
               |
               v
        HTTP STATUS CODE
               |
               v
        RETURN RESPONSE
               |
               v
        CLIENT DISPLAYS
               |
               v
             END
```

---

# 4. PRACTICAL API WORKFLOW EXAMPLES

## 4.1 Calculator API Workflow

Consider an addition operation.

**Endpoint:**

`POST /api/calculator/add`

### Request

```json
{
  "num1": 20,
  "num2": 10
}
```

### Workflow

1. The user enters 20 and 10.
2. The frontend sends a POST request.
3. The API endpoint receives the request.
4. The backend validates both numbers.
5. The controller calls the addition service.
6. The service performs the calculation.
7. The backend generates the JSON response.
8. The frontend receives and displays the result.

### Response

```json
{
  "success": true,
  "operation": "addition",
  "num1": 20,
  "num2": 10,
  "result": 30
}
```

HTTP Status:

`200 OK`

## 4.2 Digital Clock API Workflow

Consider retrieving the current date and time.

**Endpoint:**

`GET /api/clock/current`

### Workflow

1. The user opens the digital clock application.
2. The frontend sends a GET request.
3. The backend receives the request.
4. The controller calls the clock service.
5. The clock service obtains the current date and time.
6. The backend generates a JSON response.
7. The frontend receives the response.
8. The frontend displays the time and date.

### Response

```json
{
  "success": true,
  "time": "10:30:45",
  "date": "2026-12-22",
  "timezone": "Asia/Kolkata",
  "format": "24-hour"
}
```

HTTP Status:

`200 OK`

---

# 5. API TESTING WORKFLOW USING POSTMAN

## 5.1 What is Postman?

Postman is an API development and testing platform used to send HTTP requests, inspect responses, organize API collections and automate API testing.

It allows developers and testers to verify API functionality without requiring a complete frontend application.

## 5.2 Postman Testing Process

**Step 1 – Open Postman**

Launch the Postman application or web interface.

**Step 2 – Create a Request**

Create a new HTTP request.

**Step 3 – Select the HTTP Method**

Choose the appropriate method, such as GET or POST.

**Step 4 – Enter the API Endpoint**

Provide the API URL.

Example:

`http://127.0.0.1:8000/api/calculator/add`

**Step 5 – Configure Headers**

For JSON requests, add:

`Content-Type: application/json`

**Step 6 – Enter the Request Body**

Select raw and JSON format.

Example:

```json
{
  "num1": 20,
  "num2": 10
}
```

**Step 7 – Send the Request**

Click the Send button.

**Step 8 – Verify the Response**

Check:

- Response body.
- HTTP status code.
- Response headers.
- Response time.

**Step 9 – Compare Expected and Actual Results**

Verify whether the actual result matches the expected result.

**Step 10 – Record the Test Result**

Mark the test as Pass or Fail and record defects if identified.

## 5.3 API Test Scenarios

The following scenarios should be verified for each applicable endpoint.

| Test Scenario | Purpose |
|---|---|
| Valid Input | Verify successful execution |
| Missing Parameters | Check handling of missing information |
| Invalid Data Types | Check rejection of incorrect data types |
| Null Values | Verify null-value handling |
| Empty Values | Check empty input handling |
| Boundary Values | Verify minimum and maximum values |
| Incorrect Endpoint | Verify 404 handling |
| Incorrect HTTP Method | Verify 405 handling where applicable |
| Error Response | Verify error structure and status code |
| Response Time | Measure API response time |

## 5.4 API Test Report Format

Every test case should be documented with the following information.

| Field | Description |
|---|---|
| API Test Case ID | Unique test case identifier |
| Endpoint | API URL |
| HTTP Method | GET, POST, PUT, PATCH or DELETE |
| Request Body | Input sent to the API |
| Expected Response | Expected output |
| Actual Response | Actual output received |
| Status Code | HTTP response status |
| Pass / Fail | Test execution result |
| Defect Details | Description of the identified defect |

### Example Test Case

| Field | Details |
|---|---|
| Test Case ID | CALC_API_001 |
| Endpoint | `/api/calculator/add` |
| HTTP Method | POST |
| Request Body | `{"num1":20,"num2":10}` |
| Expected Response | Result = 30 |
| Actual Response | Result = 30 |
| Status Code | 200 |
| Pass / Fail | Pass |
| Defect Details | None |

---

# 6. API DOCUMENTATION AND VERSION CONTROL WORKFLOW

## 6.1 API Documentation

API documentation describes the available endpoints and explains how developers can use them.

For this assignment, FastAPI automatically generates OpenAPI documentation.

Swagger UI:

`http://127.0.0.1:8000/docs`

ReDoc:

`http://127.0.0.1:8000/redoc`

Documentation should include:

- Endpoint details.
- HTTP methods.
- Input parameters.
- Request body.
- Response structure.
- Status codes.
- Error responses.

## 6.2 Version Control Using Git and GitHub

### What is Git?

Git is a distributed version control system used to track changes in source code.

It allows developers to maintain different versions of a project and manage code changes.

### What is GitHub?

GitHub is an online platform used to host Git repositories and collaborate on software development projects.

It helps developers store source code, documentation and project history.

### Common Git Commands

**Initialize a repository:**

```bash
git init
```

**Check modified files:**

```bash
git status
```

**Add files:**

```bash
git add .
```

**Commit changes:**

```bash
git commit -m "Initial API implementation"
```

**Connect a remote repository:**

```bash
git remote add origin <repository-url>
```

**Push changes:**

```bash
git push -u origin main
```

### Importance of Version Control

- Tracks code changes.
- Maintains project history.
- Supports collaboration.
- Helps recover previous versions.
- Organizes development work.

---

# 7. COMPLETE API DEVELOPMENT AND EXECUTION WORKFLOW

The following diagram summarizes the complete process.

```text
       API DEVELOPMENT WORKFLOW
                  |
                  v
          REQUIREMENT ANALYSIS
                  |
                  v
              API DESIGN
                  |
                  v
          TECHNOLOGY SELECTION
                  |
                  v
           ENVIRONMENT SETUP
                  |
                  v
          API IMPLEMENTATION
                  |
                  v
            RUN API SERVER
                  |
                  v
              API TESTING
                  |
                  v
          API DOCUMENTATION
                  |
                  v
              DEPLOYMENT
                  |
                  v
        MONITORING AND MAINTENANCE
                  |
                  v
                 END
```

During execution, the developed API follows a separate request-response workflow:

```text
        CLIENT REQUEST
              |
              v
        API ENDPOINT
              |
              v
       BACKEND CONTROLLER
              |
              v
       INPUT VALIDATION
              |
              v
        BUSINESS LOGIC
              |
              v
       DATABASE (IF NEEDED)
              |
              v
        API RESPONSE
              |
              v
        CLIENT RECEIVES
              |
              v
             END
```

---

# 8. CONCLUSION

API Workflow provides a systematic approach to developing and using APIs.

It starts with requirement analysis and API design, followed by technology selection, environment setup, implementation and testing.

After successful testing, APIs are documented and deployed so that other applications can access their functionality.

The execution workflow explains how requests travel from clients to servers, how backend components process them and how responses are returned.

Understanding these workflows provides the foundation for implementing, testing and maintaining the Calculator REST API and Digital Clock API as part of Fracaso Task 3.b.

---

# 9. REFERENCES

1. FastAPI Documentation – https://fastapi.tiangolo.com/
2. Postman Learning Center – https://learning.postman.com/
3. MDN Web Docs – https://developer.mozilla.org/en-US/docs/Web/HTTP
4. OpenAPI Specification – https://spec.openapis.org/oas/latest.html
5. Pytest Documentation – https://docs.pytest.org/
6. Git Documentation – https://git-scm.com/doc
7. GitHub Documentation – https://docs.github.com/

**End of Document**