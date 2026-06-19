# FastFood Express Web

## Overview

FastFood Express Web is a web application designed to provide a modern and user-friendly platform for managing and displaying fast-food products and services. The project consists of a frontend application and a local Python backend that communicate through a REST API.

## Project Objective

The objective of this project is to develop an intuitive web platform that allows users to interact with fast-food-related services while applying best practices in web development, user interface design, and client-server architecture.

## Features

* User-friendly and responsive interface.
* Integration between frontend and backend through a REST API.
* Modular architecture for easier maintenance and scalability.
* Responsive design for desktop, tablet, and mobile devices.
* High-performance backend powered by FastAPI.
* Easy local development setup.

## Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript
* Node.js
* npm

### Backend

* Python 3.10+
* FastAPI
* Uvicorn

## Team Members and Roles

| Team Member         | Role                          |
| ------------------- | ----------------------------- |
| Torres Yucra        | Frontend Lead                 |
| Linares Salvatierra | UI Design                     |
| Huere Marchan       | Frontend Developer            |
| Pariona Narva       | Responsive Design and Testing |

## Project Status

🟡 In Development

The project is currently under development and testing. Core functionalities are being implemented and optimized to ensure a smooth user experience and proper integration between the frontend and backend components.

---

## Functional Requirements

| Code  | Requirement                                                                                    |
| ----- | ---------------------------------------------------------------------------------------------- |
| RF-01 | The system must display the fast-food product catalog obtained from the backend.               |
| RF-02 | The user must be able to add products to the shopping cart.                                    |
| RF-03 | The system must automatically calculate the total order amount based on the selected products. |
| RF-04 | The system must allow creating and storing orders through the backend API.                     |

## Non-Functional Requirements

| Code   | Requirement                                                                                      |
| ------ | ------------------------------------------------------------------------------------------------ |
| RNF-01 | The interface must be intuitive and easy to use for any user.                                    |
| RNF-02 | The system must respond to requests in less than 3 seconds under normal conditions.              |
| RNF-03 | The application must be compatible with modern web browsers (Chrome, Edge, Firefox, and Safari). |
| RNF-04 | The frontend and backend must communicate through HTTP requests using JSON format.               |

---

## Requirements

* Node.js and npm
* Python 3.10+ (or compatible version)
* `uvicorn` and `fastapi` installed for the backend

## Initial Setup

### 1. Install Node.js Dependencies

```bash
npm install
```

### 2. Install Python Dependencies

```bash
pip install -r backend/requirements.txt
```

## Run the Frontend

```bash
npm start
```

Then open:

```text
http://localhost:3000
```

in your browser.

## Run the Python Backend

```bash
npm run start:api
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

## Note

The website consumes the local API available at:

```text
http://127.0.0.1:8000
```
