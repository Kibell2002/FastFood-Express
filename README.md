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

