# 🚀 FastAPI Media Hub

A production-ready, scalable, and extensible Media Hub API built with FastAPI, MongoDB, Beanie ODM, and JWT Authentication. This project demonstrates modern backend development practices, clean architecture, asynchronous programming, API security, logging, and media management capabilities.

---

# 📌 Overview

FastAPI Media Hub is a centralized platform for managing and organizing media content such as articles, videos, podcasts, books, and user favorites. The application provides secure authentication, activity tracking, API usage logging, and media bookmarking functionality.

Designed as a portfolio-quality project, it showcases:

* FastAPI REST API Development
* MongoDB Integration
* Beanie ODM
* JWT Authentication
* Async Python Programming
* Repository & Service Architecture
* API Documentation
* Production-Ready Project Structure
* Docker Deployment Ready
* Cloud Deployment Ready

---

# ✨ Features

## Authentication

* User Registration
* User Login
* JWT Access Token Generation
* Password Hashing using bcrypt
* Protected Routes
* Role-Based User Management

## User Management

* Create User Accounts
* Manage User Profiles
* Active/Inactive User Status
* User Activity Tracking

## Media Management

* Store Media Information
* Categorize Content
* Save URLs and References
* Support Multiple Media Types

## Favorites

* Add Favorite Media
* Remove Favorites
* Retrieve User Favorites
* Personalized Media Collections

## Activity Tracking

* User Action Logging
* Activity History
* Audit Trail Support

## API Logging

* Endpoint Tracking
* HTTP Method Tracking
* Status Code Logging
* Request Monitoring

## Documentation

* Swagger UI
* ReDoc Documentation
* OpenAPI Specification

---

# 🏗️ Project Architecture

```text
fastapi-media-hub/
│
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── auth.py
│   │       ├── users.py
│   │       ├── favorites.py
│   │       ├── activities.py
│   │       └── health.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── security.py
│   │   └── dependencies.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── favorite.py
│   │   ├── activity.py
│   │   └── api_log.py
│   │
│   ├── schemas/
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── favorite.py
│   │   └── activity.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── user_service.py
│   │   ├── favorite_service.py
│   │   └── activity_service.py
│   │
│   ├── middleware/
│   │   └── api_logger.py
│   │
│   └── main.py
│
├── tests/
├── requirements.txt
├── .env.example
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

# 🛠️ Technology Stack

| Category          | Technology       |
| ----------------- | ---------------- |
| Backend Framework | FastAPI          |
| Language          | Python 3.12+     |
| Database          | MongoDB          |
| ODM               | Beanie           |
| Database Driver   | Motor            |
| Validation        | Pydantic         |
| Authentication    | JWT              |
| Password Security | Passlib + bcrypt |
| API Documentation | Swagger / ReDoc  |
| ASGI Server       | Uvicorn          |
| Containerization  | Docker           |
| Version Control   | Git              |

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/Siva-Dev-001/fastapi-api-hub.git

cd fastapi-api-hub
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / MacOS

```bash
python3 -m venv venv

source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a `.env` file:

```env
APP_NAME=FastAPI Media Hub

MONGO_URI=mongodb://localhost:27017

DATABASE_NAME=media_hub

SECRET_KEY=your-secret-key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

# ▶️ Run Application

```bash
uvicorn app.main:app --reload
```

Application URL:

```text
http://localhost:8000
```

---

# 📚 API Documentation

After successful startup:

### Swagger UI

```text
http://localhost:8000/docs
```

### ReDoc

```text
http://localhost:8000/redoc
```

### OpenAPI JSON

```text
http://localhost:8000/openapi.json
```

---

# 🗄️ MongoDB Setup

Start MongoDB locally:

```bash
mongod
```

Or using Docker:

```bash
docker run -d \
-p 27017:27017 \
--name mongodb \
mongo:latest
```

---

# 🔑 Authentication Flow

### Register

```http
POST /api/v1/auth/register
```

### Login

```http
POST /api/v1/auth/login
```

### Response

```json
{
  "access_token": "jwt_token",
  "token_type": "bearer"
}
```

### Use Token

```http
Authorization: Bearer <access_token>
```

---

# 📈 Example API Endpoints

## Health Check

```http
GET /api/v1/health
```

## Register User

```http
POST /api/v1/auth/register
```

## Login

```http
POST /api/v1/auth/login
```

## Get Current User

```http
GET /api/v1/users/me
```

## Add Favorite

```http
POST /api/v1/favorites
```

## Get Favorites

```http
GET /api/v1/favorites
```

## User Activities

```http
GET /api/v1/activities
```

---

# 🧪 Testing

Run all tests:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=app
```

---

# 🐳 Docker Deployment

Build Image:

```bash
docker build -t fastapi-media-hub .
```

Run Container:

```bash
docker run -p 8000:8000 fastapi-media-hub
```

Using Docker Compose:

```bash
docker-compose up -d
```

---

# ⚠️ Dependency Version Compatibility

This project has been tested with the following package versions:

```text
fastapi==0.116.1
uvicorn==0.35.0
beanie==1.30.0
motor==3.7.1
pymongo==4.13.2
pydantic==2.11.7
email-validator==2.2.0
python-jose==3.5.0
passlib[bcrypt]==1.7.4
```

Using incompatible versions may cause:

```text
TypeError: MotorDatabase object is not callable
```

or other Beanie initialization issues.

Always install dependencies from:

```bash
pip install -r requirements.txt
```

---

# 🚀 Future Enhancements

* Media Search
* Full-Text Search
* Vector Search with MongoDB Atlas
* AI-Powered Recommendations
* Content Summarization
* OpenAI Integration
* LangChain Integration
* RAG Pipeline
* User Analytics Dashboard
* Admin Panel
* Multi-Tenant Support
* AWS Deployment Pipeline

---

# 👨‍💻 Author

Developed as a production-grade FastAPI portfolio project demonstrating modern backend engineering practices, asynchronous APIs, MongoDB integration, authentication, logging, and scalable software architecture.

If you find this project useful, consider giving it a ⭐ on GitHub.
