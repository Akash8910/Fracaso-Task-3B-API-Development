# API FUNDAMENTALS
## Task 3.b – API Development, Architecture and Testing

**Organization:** Fracaso Smart Tech Pvt. Ltd.  
**Document:** API Fundamentals  
**Technology Focus:** Python, FastAPI, REST API, HTTP, JSON  
**Purpose:** Understanding API concepts, history, architecture and practical applications.

---

# 1. HISTORY AND EVOLUTION OF APIs

## 1.1 Introduction to the History of APIs

APIs (Application Programming Interfaces) have played an important role in the development of computer software. They allow different software components, applications and systems to communicate and exchange information.

However, APIs did not originally begin as internet-based communication systems. Their development started much earlier, when programmers needed a structured way to interact with operating systems, libraries and other software components.

As computer technology evolved, applications became more complex. Software systems needed to communicate not only with components on the same computer but also with programs running on different computers.

This requirement led to the evolution of APIs from simple programming interfaces into modern web-based communication systems.

The evolution of APIs can be understood through several important stages.

## 1.2 Early Computing Era – 1940s to 1960s

During the early days of computing, programs were developed using machine instructions and assembly languages.

Computers were large, expensive machines, and software development was closely connected to the underlying hardware.

At this stage, there were no modern web APIs.

Programmers interacted with hardware and software using low-level instructions and system-specific mechanisms.

As programming languages evolved, reusable software components and libraries became increasingly important.

For example, a programmer could use an existing mathematical library instead of writing every mathematical operation from scratch.

This introduced the foundation of software interfaces.

**Key developments:**
- Machine-level programming.
- Assembly languages.
- Development of higher-level programming languages such as FORTRAN and COBOL.
- Reusable software libraries.
- Early programming interfaces.

**Importance:** Programmers began using predefined functions and interfaces to interact with existing software components.

## 1.3 Software Libraries and Operating System APIs – 1960s to 1970s

As operating systems and programming languages developed, applications needed standardized ways to access system functionality.

This led to the growth of APIs within operating systems and software libraries.

An API allowed programmers to use predefined functions without understanding the internal implementation of those functions.

For example, an application could use operating system functions to:
- Read and write files.
- Access memory.
- Manage processes.
- Interact with hardware.
- Perform input and output operations.

Instead of directly controlling hardware, programmers could call predefined system functions.

These interfaces made software development more organized, reusable and maintainable.

**Example:**

A program may call a file-handling function provided by an operating system rather than implementing low-level disk operations itself.

**Importance:** APIs became an important part of software development by providing reusable functionality and hiding implementation complexity.

## 1.4 Remote Procedure Call (RPC) – 1970s to 1980s

As computer networks developed, organizations started connecting multiple computers.

A new requirement emerged: How could a program running on one computer execute functionality available on another computer?

This led to the development of Remote Procedure Call (RPC).

RPC was introduced as a way for one program to request the execution of a procedure on another computer over a network.

It allowed developers to call remote functions in a manner that resembled calling local functions.

**Example:**

Imagine a company has two computers:

- Computer A handles employee information.
- Computer B manages salary calculations.

If Computer A needs a salary calculation, it can send a request to Computer B using a remote procedure call.

Computer B executes the calculation and returns the result.

**Important developments:**
- RPC research and implementations.
- Sun RPC / ONC RPC.
- Distributed computing systems.

**Importance:** RPC introduced structured communication between programs running on different computers.

## 1.5 Distributed Object Technologies – 1990s

During the 1990s, distributed computing and object-oriented programming became more popular.

Organizations needed software components running on different machines to communicate with each other.

Several technologies emerged to solve this problem.

### A. CORBA

CORBA stands for Common Object Request Broker Architecture.

It provided a standard approach for different applications and programming languages to communicate with distributed software objects.

### B. DCOM

DCOM stands for Distributed Component Object Model.

It was developed by Microsoft to enable communication between software components running on different computers.

### C. Java RMI

Java RMI stands for Java Remote Method Invocation.

It allowed Java applications to invoke methods on objects located in another Java Virtual Machine.

**Challenges of this period:**

- Complex configurations.
- Platform compatibility issues.
- Tight coupling between systems.
- Difficult deployment and maintenance.
- Network communication complexity.

**Importance:** These technologies improved distributed software communication but also highlighted the need for simpler, more standardized web-based interfaces.

## 1.6 XML-RPC and SOAP – Late 1990s to Early 2000s

With the growth of the internet, organizations needed standardized methods to exchange information between applications over networks.

This led to the development of web services.

### A. XML-RPC

XML-RPC is a remote procedure call protocol that uses XML to encode requests and responses.

It allowed applications written in different programming languages to communicate using a structured message format.

### B. SOAP

SOAP stands for Simple Object Access Protocol.

It is a messaging protocol used to exchange structured information between applications.

SOAP commonly uses XML to represent request and response messages.

It can work over different transport protocols, including HTTP and SMTP.

SOAP-based web services introduced additional standards for describing services, messages and security.

Important related technologies included:

- WSDL – Web Services Description Language, used to describe web service operations and interfaces.
- XML Schema (XSD) – Used to define the structure and data types of XML documents.
- WS-Security – Provides standards for securing SOAP messages.

**Example:**

A banking application may communicate with another financial system using a SOAP web service to exchange structured transaction information.

**Advantages:**
- Platform independence.
- Standardized message structures.
- Formal service descriptions.
- Enterprise security and transaction standards.

**Limitations:**
- XML messages can be lengthy.
- Implementation can be complex.
- Message processing may require additional overhead.

**Importance:** SOAP helped establish standardized communication between applications built using different technologies.

## 1.7 REST Architecture – 2000

REST stands for Representational State Transfer.

It was introduced by Roy Fielding in his 2000 doctoral dissertation, *Architectural Styles and the Design of Network-based Software Architectures*.

REST was proposed as an architectural style for distributed systems, building on the principles of the World Wide Web.

Instead of focusing primarily on remote procedure calls, REST organizes communication around resources.

A resource can represent:
- A user.
- A product.
- An order.
- A payment.
- A student.

Each resource can be identified through a URI (Uniform Resource Identifier).

HTTP methods are used to perform operations on those resources.

**Example:**

`GET /api/students`

Retrieves student information.

`POST /api/students`

Creates a new student.

`PUT /api/students/101`

Updates a student resource.

`DELETE /api/students/101`

Deletes a student resource.

**Important REST principles:**
- Client-server architecture.
- Stateless communication.
- Cacheability.
- Uniform interface.
- Layered system.
- Optional code-on-demand.

REST became widely adopted because it works naturally with web technologies and standard HTTP communication.

**Importance:** REST established a simple and flexible architectural approach for designing modern web APIs.

## 1.8 Growth of Public Web APIs – 2000s

During the 2000s, internet-based applications and web services grew rapidly.

Companies began exposing their services through APIs so that external developers could access their functionality.

Some notable examples include:

- Amazon's early public APIs, including its product and affiliate services.
- Flickr API, introduced in 2004.
- Google Maps API, introduced in 2005.
- Other APIs that enabled access to search, maps, payments and online services.

This changed the way applications were developed.

Instead of building every feature independently, developers could integrate existing services into their applications.

**Example:**

An e-commerce application could integrate:
- A payment gateway API.
- A location API.
- An email notification API.
- A shipping service API.

**Importance:** APIs became a way for businesses to share functionality, integrate services and build applications using existing platforms.

## 1.9 AJAX and JSON – 2000s

Another important development was AJAX.

AJAX stands for Asynchronous JavaScript and XML.

It allowed web applications to communicate with servers in the background without requiring the entire webpage to reload.

This improved the responsiveness and interactivity of web applications.

For example, when a user searches for a product, the application can request matching results from the server and display them without refreshing the complete page.

Although AJAX originally included XML in its name, it is not limited to XML. Modern applications commonly use JSON.

### Growth of JSON

JSON stands for JavaScript Object Notation.

It became popular because it is lightweight, readable and easy to process.

Example:

```json
{
  "name": "Akash",
  "role": "Developer",
  "skills": ["Python", "JavaScript", "React"]
}
```

**Importance:** AJAX improved asynchronous communication, while JSON provided a convenient format for exchanging structured data.

## 1.10 Modern API Development – 2010s

During the 2010s, smartphones, cloud computing, microservices and large-scale web applications became increasingly popular.

Applications needed APIs that could support different clients, including:

- Web browsers.
- Android applications.
- iOS applications.
- Desktop applications.
- Other backend services.

Several API technologies developed during this period.

### A. REST APIs

REST APIs became widely used for web and mobile application development.

They commonly use HTTP methods and JSON for communication.

### B. GraphQL – 2012 and 2015

GraphQL was developed internally at Facebook in 2012 and publicly open-sourced in 2015.

It is a query language and runtime for APIs.

GraphQL allows clients to request exactly the data they need.

For example, a client can request a user's name and email without receiving unnecessary information about that user.

### C. gRPC – 2015

gRPC is a high-performance remote procedure call framework initially developed by Google.

It commonly uses:
- HTTP/2.
- Protocol Buffers.
- Strongly defined service contracts.

It is particularly useful for communication between backend services in distributed systems.

### D. Microservices Architecture

Microservices architecture divides a large application into smaller, independently deployable services.

Each service handles a specific business responsibility.

For example, an e-commerce system may contain:

- User Service.
- Product Service.
- Order Service.
- Payment Service.
- Notification Service.

These services communicate through APIs or messaging systems.

**Importance:** APIs became the foundation for connecting independent services, mobile applications, cloud platforms and large-scale distributed systems.

## 1.11 Modern API Development – 2020s to Present

Today, APIs are essential components of almost every modern software ecosystem.

They are used in:

- Cloud computing.
- Artificial intelligence.
- Machine learning.
- Internet of Things (IoT).
- E-commerce.
- Banking.
- Healthcare.
- Mobile applications.
- Microservices.
- Automation platforms.

Modern API development includes several approaches.

### A. REST APIs

Used for resource-based communication between applications.

### B. GraphQL APIs

Used when clients need flexible data queries and control over the information they receive.

### C. gRPC

Used for efficient communication between backend services.

### D. WebSocket APIs

Used for continuous, bidirectional communication.

Examples:
- Live chat applications.
- Real-time notifications.
- Live dashboards.
- Multiplayer games.

### E. Webhooks

Webhooks allow one system to notify another system automatically when a particular event occurs.

Example:

When a payment succeeds, a payment provider can send a notification to the application's backend through a webhook.

### F. AI APIs

AI APIs allow applications to access artificial intelligence capabilities.

Examples include:
- Text generation.
- Image recognition.
- Speech recognition.
- Language translation.
- Machine learning predictions.

**Importance:** APIs now connect applications, cloud services, intelligent systems and physical devices.

## 1.12 API Evolution Timeline

| Period | Major Development | Purpose |
|---|---|---|
| 1940s–1960s | Early software interfaces and libraries | Reusable programming functionality |
| 1960s–1970s | Operating system APIs | Access system functionality |
| 1970s–1980s | RPC | Remote function execution |
| 1990s | CORBA, DCOM, Java RMI | Distributed object communication |
| Late 1990s | XML-RPC and SOAP | Standardized web services |
| 2000 | REST | Resource-based web architecture |
| 2000s | Public Web APIs, AJAX and JSON | Web application integration |
| 2010s | GraphQL, gRPC and microservices | Flexible and scalable communication |
| 2020s–Present | AI APIs, Webhooks, cloud and IoT APIs | Intelligent and interconnected applications |

## 1.13 Conclusion of API History

The evolution of APIs demonstrates how software communication has changed over time.

Initially, APIs were mainly used to connect software components within a computer. Later, technologies such as RPC and distributed object systems enabled communication between computers.

SOAP introduced standardized web services, while REST provided a flexible architectural approach based on web resources and HTTP.

Modern APIs support communication between web applications, mobile applications, cloud platforms, microservices, AI systems and connected devices.

Today, APIs are not just a technical feature. They are a fundamental part of modern software architecture.

---

# 2. UNDERSTANDING API FUNDAMENTALS

API fundamentals can be understood through four important questions:

1. WHAT – What is an API and what are its components?
2. WHY – Why do applications need APIs?
3. HOW – How does API communication work?
4. WHEN – When should APIs and different HTTP methods be used?

# 2.1 WHAT – Understanding API Concepts

## 2.1.1 What is an API?

API stands for Application Programming Interface.

An API is a set of rules, protocols and definitions that allows two different software applications or systems to communicate and exchange information.

In simple terms, an API acts as a communication bridge between applications.

It defines how one application can request a service or information from another application and how the receiving application should respond.

### Real-World Example: Restaurant

Consider a restaurant where a customer places an order.

There are three participants:

1. Customer – Selects food and places an order.
2. Waiter – Receives the order and communicates it to the kitchen.
3. Kitchen – Prepares the food and returns it.

The waiter acts as an intermediary between the customer and the kitchen.

Similarly, an API receives a request from one application, communicates with the required system and returns the response.

### Technical Example: Calculator Application

Suppose a user enters two numbers into a calculator application.

The frontend sends the following information to the backend through an API:

```json
{
  "num1": 20,
  "num2": 10
}
```

The backend processes the request and performs the addition operation.

The API returns the result:

```json
{
  "success": true,
  "operation": "addition",
  "result": 30
}
```

The frontend receives the response and displays the result to the user.

### Main Characteristics of an API

- Provides a communication interface between software systems.
- Defines rules for exchanging information.
- Allows applications to use functionality provided by other applications.
- Hides internal implementation details.
- Supports integration between different technologies.
- Can enforce security and access restrictions.

**Conclusion:** An API provides a structured way for different software applications to communicate and exchange data without requiring them to understand each other's internal implementation.

## 2.1.2 What is a REST API?

REST stands for Representational State Transfer.

REST is an architectural style used to design APIs for communication between clients and servers.

A REST API follows REST architectural constraints and commonly uses HTTP methods to perform operations on resources.

In simple terms, a REST API provides a structured way to create, retrieve, update and delete information.

### REST API Example: Student Management System

Suppose an application manages student information.

The application may need to perform the following operations:

| Operation | HTTP Method | Endpoint |
|---|---|---|
| Retrieve all students | GET | `/api/students` |
| Retrieve one student | GET | `/api/students/101` |
| Create a student | POST | `/api/students` |
| Replace student information | PUT | `/api/students/101` |
| Partially update student information | PATCH | `/api/students/101` |
| Delete a student | DELETE | `/api/students/101` |

Each endpoint identifies a resource or collection of resources.

The HTTP method determines the intended operation.

### Important REST Architectural Constraints

**1. Client-Server Architecture**

The client and server operate independently.

The client handles user interaction, while the server manages business logic and data.

They communicate through a defined interface.

**2. Statelessness**

Every request must contain the information required for the server to process it.

The server does not depend on stored client session state to understand individual requests.

For example, a request can include an authentication token when accessing a protected resource.

**3. Cacheability**

Responses should indicate whether they can be cached.

Caching can reduce unnecessary requests and improve performance.

**4. Uniform Interface**

Communication should follow consistent rules.

Resources are identified through URIs, and standard methods are used to interact with them.

**5. Layered System**

A client does not necessarily know whether it is communicating directly with the main application server or through an intermediary such as a gateway or proxy.

**6. Code on Demand (Optional)**

A server can optionally provide executable code to a client.

This constraint is optional in REST.

### Characteristics of REST APIs

- Commonly use HTTP or HTTPS.
- Use resource-based URLs.
- Support standard HTTP methods.
- Commonly exchange JSON data.
- Follow stateless communication.
- Can be used by web, mobile and other applications.

**Conclusion:** A REST API is an API designed using REST architectural principles to provide standardized communication between clients and servers.

## 2.1.3 What are HTTP and HTTPS?

### HTTP

HTTP stands for HyperText Transfer Protocol.

It is an application-layer protocol used for communication between clients and servers.

It defines how requests are sent and how responses are returned.

For example, when a browser requests information from a website, it sends an HTTP request to the server.

### How HTTP Works

1. The client sends an HTTP request.
2. The server receives the request.
3. The server processes the request.
4. The server generates an HTTP response.
5. The client receives and processes the response.

HTTP messages contain information such as:
- Request method.
- URL.
- Headers.
- Optional request body.
- Status code in responses.
- Optional response body.

### HTTPS

HTTPS stands for HyperText Transfer Protocol Secure.

It is HTTP communication protected by Transport Layer Security (TLS).

TLS provides encryption, integrity protection and server authentication.

For example:

HTTP: `http://example.com`

HTTPS: `https://example.com`

### Difference Between HTTP and HTTPS

| HTTP | HTTPS |
|---|---|
| HyperText Transfer Protocol | HyperText Transfer Protocol Secure |
| HTTP itself does not encrypt transmitted data. | Uses TLS to encrypt communication. |
| Default port: 80 | Default port: 443 |
| Does not provide TLS-based server authentication. | TLS certificates help authenticate the server. |
| Unsuitable for transmitting sensitive information without additional protection. | Suitable for protecting sensitive information in transit. |

### Why HTTPS is Important

- Protects sensitive information during transmission.
- Helps prevent unauthorized reading of network traffic.
- Protects data integrity during communication.
- Helps verify the server's identity.
- Reduces the risk of certain network attacks.

**Conclusion:** HTTP defines communication between clients and servers, while HTTPS provides that communication with TLS security.

## 2.1.4 What are Endpoints, Requests and Responses?

These are fundamental components of API communication.

### A. Endpoint

An endpoint is a specific URL or address through which a client accesses a particular API operation or resource.

In simple terms, an endpoint is the address where an API operation is available.

Example:

`POST /api/calculator/add`

Explanation:

- `/api` – API route prefix.
- `/calculator` – Calculator module.
- `/add` – Specific operation.

Other examples:

| Endpoint | Purpose |
|---|---|
| `/api/users` | Access user information |
| `/api/products` | Access product information |
| `/api/orders` | Access order information |
| `/api/calculator/add` | Perform addition |

An endpoint generally works together with an HTTP method to identify the intended API operation.

### B. Request

An API request is a message sent by a client application to a server to retrieve information or perform an operation.

A request commonly contains the following components:

**1. HTTP Method**

Specifies the intended operation.

Examples: GET, POST, PUT, PATCH and DELETE.

**2. URL / Endpoint**

Identifies the server resource or API operation.

**3. Request Headers**

Provide additional information about the request.

Examples:
- Content-Type.
- Authorization.
- Accept.

**4. Request Parameters**

Provide additional values through the URL.

Examples:
- Path parameters.
- Query parameters.

**5. Request Body**

Contains information sent to the server.

It is commonly used with POST, PUT and PATCH requests.

Example:

```http
POST /api/calculator/add
Content-Type: application/json
```

Request body:

```json
{
  "num1": 20,
  "num2": 10
}
```

### C. Response

An API response is a message returned by the server after processing a request.

It informs the client about the result of the operation.

A response commonly contains:

**1. Status Code**

Indicates the result of the request.

**2. Response Headers**

Provide additional information about the response.

**3. Response Body**

Contains the requested information, operation result or error details.

Example:

```json
{
  "success": true,
  "operation": "addition",
  "result": 30
}
```

The server may return the status code `200 OK`.

### Common HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK – Request successful |
| 201 | Created – Resource created |
| 204 | No Content – Successful request without a response body |
| 400 | Bad Request – Invalid request |
| 401 | Unauthorized – Authentication required or invalid |
| 403 | Forbidden – Access denied |
| 404 | Not Found – Resource not found |
| 405 | Method Not Allowed |
| 422 | Unprocessable Content – Request content cannot be processed |
| 500 | Internal Server Error |

### Complete Request-Response Example

Suppose a user enters 20 and 10 in a calculator.

1. The frontend collects the numbers.
2. The frontend sends a POST request to `/api/calculator/add`.
3. The backend receives the request.
4. The backend processes the addition operation.
5. The backend returns the result.
6. The frontend displays 30.

**Summary:**

- Endpoint: Where to send the request.
- Request: What the client sends.
- Response: What the server returns.

## 2.1.5 What is JSON?

JSON stands for JavaScript Object Notation.

It is a lightweight, language-independent data-interchange format used to represent and exchange structured information between applications.

JSON is commonly used in REST API communication because it is readable, compact and easy to process.

### Example

Suppose a user registers in an application.

The frontend sends user information in JSON format:

```json
{
  "name": "Akash",
  "email": "akash@example.com",
  "age": 21,
  "isActive": true
}
```

The backend receives the JSON data and processes the information.

### JSON Data Types

| Data Type | Example |
|---|---|
| String | `"Akash"` |
| Number | `21` |
| Boolean | `true` |
| Array | `["Python", "JavaScript"]` |
| Object | `{"name": "Akash"}` |
| Null | `null` |

### How JSON Works in API Communication

1. The frontend collects user information.
2. The information is represented in JSON format.
3. The frontend sends the JSON data to the backend.
4. The backend reads and processes the information.
5. The backend prepares a JSON response.
6. The frontend receives and displays the response.

### Advantages of JSON

- Easy to read and understand.
- Lightweight data format.
- Supported by many programming languages.
- Suitable for exchanging structured information.
- Commonly supported by modern API frameworks.

**Important:** JSON is a data format. It is not a programming language, database or communication protocol.

**Conclusion:** JSON provides a standardized and convenient way to exchange structured information between different software applications.

## 2.1.6 Difference Between Frontend, Backend and API

Frontend, backend and API are three important components of modern application architecture.

### A. Frontend

The frontend is the user-facing part of an application that users can see and interact with.

It is also called the presentation layer or client side.

Examples:
- Login page.
- Registration form.
- Buttons.
- Navigation menus.
- Dashboards.
- Product listings.

**Technologies:**
- HTML.
- CSS.
- JavaScript.
- React.
- Angular.
- Vue.js.

**Responsibilities:**
- Display information.
- Collect user input.
- Handle user interactions.
- Send requests to backend services.
- Display API responses.

### B. Backend

The backend is the server-side part of an application.

It handles incoming requests, executes business logic, manages application data and communicates with databases and external services.

Examples:
- Checking login credentials.
- Processing payments.
- Calculating product prices.
- Managing user accounts.
- Saving orders.
- Retrieving product information.

**Technologies:**
- Python.
- Java.
- Node.js.
- PHP.
- Django.
- FastAPI.
- Flask.
- Express.js.

**Responsibilities:**
- Process requests.
- Execute business logic.
- Validate information.
- Manage database operations.
- Apply security rules.
- Generate responses.

### C. API

An API is the communication interface that allows the frontend and backend, or different software systems, to exchange information.

It defines the rules for sending requests and receiving responses.

Examples:
- Login API.
- Registration API.
- Product API.
- Payment API.
- Calculator API.

**Responsibilities:**
- Define available operations.
- Receive and process incoming API requests.
- Provide a structured interface to backend functionality.
- Return responses.
- Apply request-level validation and access controls.

### Comparison

| Frontend | Backend | API |
|---|---|---|
| User-facing component | Server-side component | Communication interface |
| Displays information | Processes information | Defines communication rules |
| Handles user interaction | Handles business logic | Carries requests and responses |
| Collects input | Validates and processes input | Exposes functionality |
| React, HTML, CSS | Python, Node.js, Java | REST, HTTP, JSON-based interfaces |

### Real-World Example: Login Application

Suppose a user opens a login page and enters an email address and password.

**Step 1 – Frontend**

The user enters credentials and clicks the Login button.

**Step 2 – API**

The frontend sends the login information to the backend using an API.

Endpoint:

`POST /api/login`

Request:

```json
{
  "email": "akash@example.com",
  "password": "example-password"
}
```

**Step 3 – Backend**

The backend receives the request and validates the submitted information.

**Step 4 – Database**

The backend retrieves the relevant user record and verifies the password securely.

**Step 5 – API Response**

If authentication succeeds, the backend returns an appropriate response.

```json
{
  "success": true,
  "message": "Login successful"
}
```

**Step 6 – Frontend**

The frontend receives the response and displays the appropriate message or navigates the user to the dashboard.

**Conclusion:** The frontend handles user interaction, the backend handles application processing, and the API provides the communication interface between them.

---

# 2.2 WHY – Why Do Applications Need APIs?

## 2.2.1 Why do applications need APIs?

Applications need APIs because different software components and systems must communicate and exchange information to perform their functions.

Modern applications rarely operate independently. They often require data and services from multiple sources.

For example, an e-commerce application may need:
- User authentication.
- Product information.
- Payment processing.
- Delivery tracking.
- Email notifications.

APIs allow these different services to communicate.

### Main Reasons

**1. Communication Between Applications**

APIs allow applications to exchange information.

Example: A mobile application retrieves user information from a backend server through an API.

**2. Integration With External Services**

Applications can use existing services without building everything independently.

Example: A shopping application integrates a payment gateway API.

**3. Reusability**

The same API can be used by multiple applications.

Example: A login API can support a website, Android application and iOS application.

**4. Separation of Responsibilities**

Frontend and backend can be developed independently.

**5. Scalability**

Applications can expand their functionality by connecting additional services through APIs.

**6. Automation**

APIs allow software systems to perform operations automatically without manual intervention.

**Conclusion:** APIs make applications interconnected, reusable, scalable and easier to maintain.

## 2.2.2 Why can't frontend applications directly manage all business logic and database operations?

Frontend applications are designed mainly for user interaction and presentation.

They should not be responsible for controlling all business logic or directly managing sensitive database operations.

There are several important reasons.

### 1. Security

Frontend code runs on the user's device or browser.

Users can inspect and modify client-side code.

If database credentials or sensitive business logic are placed in the frontend, they may be exposed.

### 2. Business Logic Protection

Important application rules should be managed on the backend.

Example:

In an e-commerce application, the frontend may display a product price of ₹1,000.

However, the backend must calculate and verify the actual payable amount instead of blindly trusting a price supplied by the frontend.

### 3. Data Integrity

The backend validates incoming information before saving it.

This prevents invalid or unauthorized data from being stored.

### 4. Centralized Control

When business logic is managed on the backend, multiple clients can follow the same rules.

For example, a website and mobile application can use the same payment-processing logic.

### 5. Database Protection

The database should not be exposed directly to untrusted clients.

The backend provides a controlled interface for database operations.

### Example

Suppose an application allows users to transfer money.

If the frontend directly controlled the transaction, users could potentially manipulate the amount or other values.

Instead:

1. The frontend submits a transfer request.
2. The backend authenticates the user.
3. The backend validates the transaction.
4. The backend checks account permissions and available balance.
5. The backend processes the transaction.
6. The backend returns the result.

**Conclusion:** Backend-controlled business logic and database operations improve security, reliability, consistency and data integrity.

## 2.2.3 How do APIs support communication between different applications?

APIs provide a standardized communication interface that allows different applications to exchange data and use each other's functionality.

Applications may be developed using different programming languages, frameworks and platforms.

APIs help connect these applications without requiring them to use the same internal technologies.

### Example: Online Shopping Application

Consider an e-commerce application that uses multiple external services.

| Application / Service | API Function |
|---|---|
| Shopping website | Sends product and order requests |
| Authentication service | Verifies user identity |
| Payment gateway | Processes payments |
| Delivery service | Provides shipment information |
| Notification service | Sends order updates |

### Communication Process

1. The shopping application sends a request to the payment API.
2. The payment service receives the request.
3. The payment service processes the payment.
4. The payment service returns the result.
5. The shopping application updates the order status.

### Benefits

- Connects different applications.
- Supports communication across programming languages.
- Allows external service integration.
- Reduces duplicate development.
- Enables distributed application architecture.

**Conclusion:** APIs act as standardized interfaces that allow independently developed applications and services to work together.

## 2.2.4 Why are authentication, authorization and validation important?

Authentication, authorization and validation are essential for maintaining application security and data correctness.

They serve different purposes.

### A. Authentication

Authentication is the process of verifying the identity of a user or system.

In simple words, authentication answers:

**Who are you?**

Example:

A user enters an email and password to log in.

The backend verifies the credentials to determine whether the user is genuine.

Common authentication methods:
- Username and password.
- Multi-factor authentication.
- API keys.
- Access tokens.
- OAuth 2.0 and OpenID Connect.

### B. Authorization

Authorization determines what an authenticated user is allowed to access or perform.

In simple words, authorization answers:

**What are you allowed to do?**

Example:

Consider an application with three roles:

| Role | Permission |
|---|---|
| Admin | Manage users and application settings |
| Manager | View and manage assigned records |
| Customer | View and manage personal information |

Even if a customer successfully logs in, they should not be allowed to access administrative functions.

### C. Validation

Validation is the process of checking whether incoming data satisfies the required rules before processing or storing it.

Example:

Suppose an API expects two numbers for addition.

Valid request:

```json
{
  "num1": 20,
  "num2": 10
}
```

Invalid request:

```json
{
  "num1": "hello",
  "num2": 10
}
```

The backend should reject the invalid data with an appropriate error response.

### Difference Between Authentication, Authorization and Validation

| Concept | Purpose | Question |
|---|---|---|
| Authentication | Verify identity | Who are you? |
| Authorization | Check permissions | What can you access? |
| Validation | Check data correctness | Is the input valid? |

### Why They Are Important

- Prevent unauthorized access.
- Protect sensitive information.
- Restrict operations based on user roles.
- Prevent invalid data from entering the system.
- Maintain application reliability.
- Reduce security risks.

**Conclusion:** Authentication verifies identity, authorization controls permissions, and validation ensures that incoming data follows the expected rules.

---

# 2.3 HOW – How Does API Communication Work?

## 2.3.1 How does an API request travel from the client to the server?

An API request follows a sequence of communication steps between the client and server.

The client may be a web browser, mobile application or another backend service.

### Request-Response Lifecycle

**Step 1 – User Interaction**

The user performs an action in the frontend.

Example: A user enters two numbers and clicks the Calculate button.

**Step 2 – Request Preparation**

The frontend collects the information and prepares an API request.

It specifies:
- HTTP method.
- API endpoint.
- Request headers.
- Request parameters, if required.
- Request body, if required.

**Step 3 – Sending the Request**

The frontend sends the request through the network using HTTP or HTTPS.

DNS may resolve the server's domain name to an IP address, and the network connection is established.

For HTTPS, TLS protects the communication.

**Step 4 – Server Receives the Request**

The server receives the incoming request through its web server or application server.

**Step 5 – API Routing**

The application identifies which endpoint and HTTP method match the request.

Example:

`POST /api/calculator/add`

The request is directed to the addition operation.

**Step 6 – Backend Processing**

The backend validates the information and executes the required business logic.

**Step 7 – Database Interaction (If Required)**

If the operation requires stored information, the backend communicates with the database.

**Step 8 – Response Generation**

The backend prepares a response containing the result or error information.

**Step 9 – Response Sent to Client**

The server returns an HTTP response containing a status code, headers and an optional body.

**Step 10 – Frontend Displays the Result**

The frontend processes the response and displays the result to the user.

**Conclusion:** API communication follows a request-response process in which the client sends information to the server, the backend processes it and the server returns the result.

## 2.3.2 How does the backend process a request?

The backend processes incoming requests through different application components.

A typical backend request-processing sequence includes:

1. Request reception.
2. Routing.
3. Authentication.
4. Authorization.
5. Input validation.
6. Business logic execution.
7. Database operations.
8. Response generation.
9. Error handling and logging.

### Example: User Login API

Endpoint:

`POST /api/login`

Request:

```json
{
  "email": "akash@example.com",
  "password": "example-password"
}
```

**Step 1 – Request Reception**

The backend receives the login request.

**Step 2 – Routing**

The application identifies the login endpoint and directs the request to the appropriate controller or route handler.

**Step 3 – Authentication Processing**

The backend verifies the submitted credentials.

**Step 4 – Validation**

The backend checks whether the email and password fields contain valid values.

**Step 5 – Business Logic**

The backend retrieves the user record and compares the submitted password against its securely stored password hash.

**Step 6 – Database Interaction**

The backend communicates with the database to retrieve the necessary user information.

**Step 7 – Response Generation**

The backend generates an appropriate success or failure response.

**Conclusion:** Backend processing ensures that every request is routed, validated, authorized and processed according to application rules.

## 2.3.3 How does an API interact with a database?

An API does not usually communicate directly with a database from the frontend.

Instead, the backend acts as an intermediary between the API request and the database.

The backend uses database queries or an ORM (Object-Relational Mapping) or ODM (Object Document Mapping) tool to perform database operations.

### Database Operations

Four common database operations are:

| Operation | Meaning | Example |
|---|---|---|
| Create | Insert new data | Add a new student |
| Read | Retrieve existing data | Get student details |
| Update | Modify existing data | Update student email |
| Delete | Remove data | Delete a student |

These operations are commonly called CRUD operations.

### Example: Student Management System

Suppose the frontend sends a request to retrieve a student's information.

Endpoint:

`GET /api/students/101`

The communication process:

1. Frontend sends the GET request.
2. Backend receives the request.
3. Backend identifies the student ID.
4. Backend queries the database.
5. Database returns the matching student record.
6. Backend prepares a JSON response.
7. Frontend displays the student information.

Example response:

```json
{
  "success": true,
  "student": {
    "id": 101,
    "name": "Akash",
    "department": "CSE-AIML"
  }
}
```

### Important Point

The backend controls database access.

It ensures that:
- Only authorized operations are performed.
- Incoming data is validated.
- Database credentials remain protected.
- Data consistency is maintained.
- Database errors are handled appropriately.

**Conclusion:** The backend acts as a controlled communication layer between APIs and databases.

## 2.3.4 How are responses and errors returned to the client?

After processing an API request, the backend generates an HTTP response.

The response communicates whether the operation succeeded or failed.

### Successful Response

Suppose the user requests an addition operation.

Request:

```json
{
  "num1": 20,
  "num2": 10
}
```

Response:

```json
{
  "success": true,
  "operation": "addition",
  "result": 30
}
```

HTTP status code:

`200 OK`

### Error Response

Suppose the user requests division by zero.

Request:

```json
{
  "num1": 20,
  "num2": 0
}
```

Response:

```json
{
  "success": false,
  "error": {
    "code": "DIVISION_BY_ZERO",
    "message": "Division by zero is not allowed"
  }
}
```

HTTP status code:

`400 Bad Request`

### Common Error Types

**1. Validation Error**

Occurs when the request contains invalid or missing information.

**2. Authentication Error**

Occurs when the user is not properly authenticated.

**3. Authorization Error**

Occurs when the user does not have permission to perform the requested operation.

**4. Resource Not Found**

Occurs when the requested resource does not exist.

**5. Server Error**

Occurs when an unexpected problem happens while processing the request.

### Importance of Error Handling

- Helps clients understand what went wrong.
- Prevents unexpected application failures.
- Improves debugging.
- Provides consistent responses.
- Helps developers identify and fix defects.

**Conclusion:** Proper response and error handling allow the client to understand the result of every API request.

---

# 2.4 WHEN – When Should APIs and HTTP Methods Be Used?

## 2.4.1 When should we create an API?

An API should be created when one software component or application needs to access functionality or information provided by another component or system through a defined interface.

### Common Situations

**1. When a frontend needs backend functionality**

Example: A login page needs an API to authenticate users.

**2. When multiple applications need the same functionality**

Example: A website and mobile application both need access to the same user information.

**3. When integrating external services**

Example: An e-commerce application needs a payment gateway API.

**4. When building a distributed application**

Example: An application uses separate user, product, payment and notification services.

**5. When automating business operations**

Example: An application automatically sends order information to a delivery service.

**6. When exposing application functionality to external developers**

Example: A company provides an API that allows external developers to retrieve product information.

### When an API May Not Be Necessary

Not every internal software function needs to become a network API.

For example, a simple mathematical function used only inside one application can be implemented as a normal function or module.

An API is useful when a defined interface is needed between independent components or systems.

## 2.4.2 When should we use GET, POST, PUT, PATCH and DELETE?

HTTP methods define the intended operation of a request.

The five commonly used methods in REST API development are GET, POST, PUT, PATCH and DELETE.

### A. GET

GET is used to retrieve information from a server.

It should not be used to modify server-side resource state.

**When to use:**

- Retrieve user information.
- Get product details.
- View student records.
- Get current date and time.
- Retrieve order history.

Example:

`GET /api/students`

Purpose: Retrieve all students.

Example response:

```json
{
  "success": true,
  "students": [
    {
      "id": 101,
      "name": "Akash"
    },
    {
      "id": 102,
      "name": "Rahul"
    }
  ]
}
```

### B. POST

POST is used to submit data to a server, commonly to create a resource or trigger an operation.

**When to use:**

- Register a new user.
- Create a product.
- Place an order.
- Submit a payment request.
- Perform a calculator operation.

Example:

`POST /api/students`

Request:

```json
{
  "name": "Akash",
  "department": "CSE-AIML"
}
```

Purpose: Create a new student.

### C. PUT

PUT is used to create or replace the state of a resource at a specified URI.

When updating an existing resource, PUT generally represents a complete replacement of the resource representation.

**When to use:**

- Replace student information.
- Replace a product record.
- Update a complete user profile.

Example:

`PUT /api/students/101`

Request:

```json
{
  "name": "Akash",
  "department": "CSE-AIML",
  "year": 3
}
```

Purpose: Replace the student resource with the supplied representation.

### D. PATCH

PATCH is used to apply partial modifications to an existing resource.

**When to use:**

- Update only a student's email.
- Change a product's price.
- Update an order status.
- Modify one field in a user profile.

Example:

`PATCH /api/students/101`

Request:

```json
{
  "department": "CSE-AIML"
}
```

Purpose: Update only the specified field.

### E. DELETE

DELETE is used to remove a resource.

**When to use:**

- Delete a student record.
- Remove a product.
- Delete a user account.
- Cancel or remove an applicable resource.

Example:

`DELETE /api/students/101`

Purpose: Delete the student resource.

### Comparison of HTTP Methods

| Method | Purpose | Typical Use |
|---|---|---|
| GET | Retrieve information | View students |
| POST | Submit data or create resources | Add a student |
| PUT | Replace a resource | Replace student details |
| PATCH | Partially update a resource | Change student email |
| DELETE | Remove a resource | Delete a student |

### Important HTTP Method Properties

- GET is safe and idempotent.
- PUT is idempotent.
- DELETE is idempotent in terms of its intended resource effect.
- POST is generally not idempotent.
- PATCH may or may not be idempotent depending on the operation.

**Safe** means the method is intended not to change the server's resource state.

**Idempotent** means repeating the same request has the same intended effect as performing it once.

## 2.4.3 When should authentication and authorization be applied?

Authentication and authorization should be applied whenever an API accesses protected resources or performs operations that require specific user permissions.

### When to Apply Authentication

Authentication should be applied when:
- A user logs into an application.
- A user accesses private information.
- A client accesses a protected API.
- A system performs a sensitive operation.
- An application needs to identify the requesting user or service.

Example:

A user must authenticate before accessing personal account information.

### When to Apply Authorization

Authorization should be applied after the identity of the user or client has been established, whenever access depends on roles, permissions or resource ownership.

Example:

An administrator may be allowed to manage all users, while a normal customer may only access their own account.

### Example: Role-Based Access Control

| Role | Permission |
|---|---|
| Admin | Manage all application records |
| Manager | Manage assigned resources |
| Customer | Access personal records |

### Why Both Are Required

Authentication alone does not mean a user can access every resource.

A successfully authenticated user must still pass authorization checks before accessing protected functionality.

**Conclusion:** Authentication verifies identity, while authorization ensures that the authenticated identity has permission to perform the requested operation.

## 2.4.4 When should an API return different HTTP status codes?

HTTP status codes communicate the result of an API request.

The backend should return an appropriate status code depending on the outcome of request processing.

HTTP status codes are divided into five categories.

### 1xx – Informational

Indicates that the request has been received and processing is continuing.

### 2xx – Successful

Indicates that the request was successfully received, understood and processed.

Common examples:

| Status | When to Use |
|---|---|
| 200 OK | Successful request |
| 201 Created | New resource created |
| 202 Accepted | Request accepted for asynchronous processing |
| 204 No Content | Successful operation without a response body |

### 3xx – Redirection

Indicates that additional action is needed to complete the request.

Common examples:

| Status | When to Use |
|---|---|
| 301 Moved Permanently | Resource has permanently moved |
| 302 Found | Temporary redirection |
| 304 Not Modified | Cached resource has not changed |

### 4xx – Client Errors

Indicates that the request has a problem or cannot be fulfilled because of a client-side issue.

Common examples:

| Status | When to Use |
|---|---|
| 400 Bad Request | Invalid request |
| 401 Unauthorized | Missing or invalid authentication |
| 403 Forbidden | Insufficient permission |
| 404 Not Found | Resource does not exist |
| 405 Method Not Allowed | Unsupported HTTP method |
| 409 Conflict | Request conflicts with the current resource state |
| 422 Unprocessable Content | Request data fails semantic validation |
| 429 Too Many Requests | Too many requests in a given period |

### 5xx – Server Errors

Indicates that the server failed to complete a valid request.

Common examples:

| Status | When to Use |
|---|---|
| 500 Internal Server Error | Unexpected server-side error |
| 502 Bad Gateway | Invalid response from an upstream server |
| 503 Service Unavailable | Server temporarily unavailable |
| 504 Gateway Timeout | Upstream server did not respond in time |

### Example: Calculator API

**Successful Addition**

Request:

```json
{
  "num1": 20,
  "num2": 10
}
```

Response:

```json
{
  "success": true,
  "result": 30
}
```

Status code: `200 OK`

**Division by Zero**

Request:

```json
{
  "num1": 20,
  "num2": 0
}
```

Response:

```json
{
  "success": false,
  "error": {
    "code": "DIVISION_BY_ZERO",
    "message": "Division by zero is not allowed"
  }
}
```

Status code: `400 Bad Request`

**Invalid Endpoint**

Request:

`GET /api/calculator/unknown`

Response:

```json
{
  "detail": "Not Found"
}
```

Status code: `404 Not Found`

**Unexpected Server Error**

If the server encounters an unexpected internal failure, it should return:

Status code: `500 Internal Server Error`

The response should not expose sensitive internal information such as database credentials, passwords or stack traces.

**Conclusion:** HTTP status codes help clients understand whether a request succeeded, needs additional action or failed because of a client-side or server-side problem.

---

# 3. OVERALL CONCLUSION

APIs are an essential part of modern application development.

They provide a standardized way for different applications, services and systems to communicate and exchange information.

Understanding API fundamentals involves knowing what APIs are, why applications need them, how requests and responses travel between systems, and when different API methods and security mechanisms should be used.

The evolution of APIs from early software interfaces to modern REST, GraphQL, gRPC and AI APIs demonstrates their growing importance in software development.

These concepts provide the foundation for the practical implementation of the Calculator REST API and Digital Clock API in Task 3.b.

---

# 4. REFERENCES

The following resources were used as references for understanding API history, architecture and fundamentals.

1. IBM – What is an API?  
   https://www.ibm.com/think/topics/api

2. Red Hat – What are Application Programming Interfaces?  
   https://www.redhat.com/en/topics/api/what-are-application-programming-interfaces

3. Roy Fielding – Architectural Styles and the Design of Network-based Software Architectures (2000).  
   https://www.ics.uci.edu/~fielding/pubs/dissertation/top.htm

4. WIPO – APIs: A Brief History.  
   https://www.wipo.int/edocs/mdocs/cws/en/wipo_webinar_standards_api_2023_1/wipoapiday2023_cousineau.pdf

5. Meta Engineering – GraphQL: A Data Query Language.  
   https://engineering.fb.com/2015/09/14/core-infra/graphql-a-data-query-language/

6. MDN Web Docs – HTTP Overview.  
   https://developer.mozilla.org/en-US/docs/Web/HTTP

7. MDN Web Docs – HTTP Request Methods.  
   https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods

8. FastAPI Documentation.  
   https://fastapi.tiangolo.com/

9. OpenAPI Specification.  
   https://spec.openapis.org/oas/latest.html

**End of Document**