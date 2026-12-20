
# PayBridge – Fintech Technical Integration Lab

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Status](https://img.shields.io/badge/Status-In_Development-orange)

## Project Overview

PayBridge is an independent fintech integration project
simulating the relationship between a technology provider
and a banking customer.

The project is inspired by modern photo-payment and
intelligent document-processing solutions.

Its objective is to demonstrate practical technical
integration, REST API development, customer onboarding,
API testing, authentication and troubleshooting.

## Business Scenario

NovaBank, a fictional banking institution, wants to
introduce automated invoice processing into its existing
banking application.

PayBridge acts as the technology provider, offering an
API that the banking customer can integrate into its
application.

The planned solution will enable customers to submit
invoices, extract payment information and automatically
populate a simulated bank transfer form.

## System Architecture

```mermaid
flowchart LR
    A[NovaBank Client] -->|HTTP Request| B[PayBridge API]
    B --> C[Python Backend]
    C -->|JSON Response| A
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API development |
| Uvicorn | Application server |
| Requests | Client-side API communication |
| Swagger UI | Interactive API documentation |
| OpenAPI | API specification |
| Postman | Planned API testing and validation |
| Tesseract OCR | Planned document recognition |
| Git and GitHub | Version control and documentation |

## Project Structure

```text
PayBridge/
├── provider/
│   └── main.py
├── customer/
├── .gitignore
└── README.md
```

## Current API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check service availability |
| GET | /docs | Interactive API documentation |
| GET | /openapi.json | OpenAPI specification |

## Installation

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```powershell
python -m pip install fastapi uvicorn requests python-multipart
```

## Running the Application

Start the backend server from the project directory:

```powershell
python -m uvicorn provider.main:app --reload
```

Base URL:

http://127.0.0.1:8000

## Health Check

Send the following HTTP request:

```http
GET /health
```

Expected response:

```json
{
  "service": "PayBridge",
  "status": "operational"
}
```

Expected HTTP status: 200 OK.

## API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

OpenAPI specification:

http://127.0.0.1:8000/openapi.json

## Troubleshooting

### Incident: HTTP 404 Not Found

During initial API testing, the client requested the root
endpoint instead of the health check endpoint.

Observed request:

GET /

Root cause:

The requested endpoint was not defined in the application.

Resolution:

Corrected the request to GET /health and successfully
received the expected JSON response.

## Development Roadmap

- [x] Establish project structure
- [x] Configure Python virtual environment
- [x] Install project dependencies
- [x] Develop initial REST API
- [x] Implement health check endpoint
- [x] Start local application server
- [x] Validate API response through browser
- [x] Troubleshoot HTTP 404 response
- [x] Access Swagger UI documentation
- [ ] Execute requests through Swagger UI
- [ ] Create Postman collection
- [ ] Implement automated API tests
- [ ] Integrate NovaBank client application
- [ ] Implement document upload endpoint
- [ ] Implement OCR and payment data extraction
- [ ] Implement OAuth 2.0 authentication
- [ ] Explore mobile SDK integration
- [ ] Develop monitoring and incident management
- [ ] Document customer onboarding and UAT

## Learning Objectives

- REST API architecture
- API integration and technical consulting
- HTTP requests and responses
- OpenAPI and Swagger documentation
- API testing and troubleshooting
- Authentication and authorization
- Intelligent document processing
- Technical customer onboarding

## Disclaimer

This is an independent educational fintech project.
It is not affiliated with Gini or any real banking
institution.

The application uses synthetic data and does not
authorize or execute real financial transactions.

## Author

Austin Oboh

MSc Business Information Systems
University of Applied Sciences Northwestern Switzerland
