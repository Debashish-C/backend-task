# FastAPI + MySQL Backend

A modern, secure backend API built with FastAPI, SQLAlchemy ORM, and MySQL database. Features JWT authentication, user management, and comprehensive API documentation.

## 🚀 Quick Start

```bash
# Clone and setup
git clone <your-repo-url>
cd backend-task

# Install dependencies
pip install -r requirements.txt

# Start MySQL database
docker-compose up -d mysql

# Run the application
./run.sh
```

Visit `http://localhost:8000/docs` for interactive API documentation.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Security](#security)
- [Deployment](#deployment)

## ✨ Features

- **JWT Authentication**: Secure token-based authentication
- **User Management**: Registration, login, profile management
- **SQLAlchemy ORM**: Modern Python ORM with async support
- **MySQL Database**: Robust relational database
- **Auto-generated API Docs**: Interactive Swagger UI and ReDoc
- **Password Security**: bcrypt hashing with salt
- **CORS Support**: Configurable cross-origin resource sharing
- **Request Validation**: Pydantic models for data validation
- **Error Handling**: Comprehensive error responses
- **Logging**: Structured logging for debugging

## 🛠 Tech Stack

- **Language**: Python 3.11+
- **Framework**: FastAPI
- **ORM**: SQLAlchemy 2.0
- **Database**: MySQL 8.0
- **Authentication**: JWT (python-jose)
- **Password Hashing**: bcrypt (passlib)
- **Validation**: Pydantic v2
- **Async Support**: asyncmy
- **Container**: Docker & Docker Compose

## 📋 Prerequisites

- **Python**: 3.11 or higher
- **Docker**: For running MySQL database
- **pip**: Python package installer
- **Git**: Version control

### Optional (for development)
- **MySQL Client**: For direct database access
- **Postman**: For API testing

## 📦 Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd backend-task
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
# MySQL Database Configuration
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=password
MYSQL_DATABASE=mydb

# JWT Configuration
JWT_SECRET_KEY=your-super-secret-key-change-this-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# Optional: Override API URL for mobile testing
# API_URL=http://192.168.1.100:8000
```

### Environment Variables Explained

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `MYSQL_HOST` | MySQL server hostname | `localhost` | ✅ |
| `MYSQL_PORT` | MySQL server port | `3306` | ✅ |
| `MYSQL_USER` | MySQL username | `root` | ✅ |
| `MYSQL_PASSWORD` | MySQL password | `password` | ✅ |
| `MYSQL_DATABASE` | MySQL database name | `mydb` | ✅ |
| `JWT_SECRET_KEY` | Secret key for JWT signing | - | ✅ |
| `JWT_ALGORITHM` | JWT algorithm | `HS256` | ❌ |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | JWT token expiration | `60` | ❌ |

## 🗄️ Database Setup

### Using Docker Compose (Recommended)

```bash
# Start MySQL database
docker-compose up -d mysql

# Check if database is running
docker ps | grep mysql
```

### Manual MySQL Setup

If you prefer to use your own MySQL instance:

1. Install MySQL 8.0
2. Create a database named `mydb`
3. Update the `.env` file with your MySQL credentials
4. The application will automatically create tables on startup

### Database Schema

The application automatically creates the following tables:

```sql
-- Users table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
```

## 🚀 Running the Application

### Method 1: Using the Run Script

```bash
# Make script executable (first time only)
chmod +x run.sh

# Run the application
./run.sh
```

### Method 2: Manual Start

```bash
# Activate virtual environment
source venv/bin/activate

# Start the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Method 3: Development Mode

```bash
# With auto-reload for development
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# With specific host/port
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## 📚 API Documentation

Once the server is running, visit:

- **Interactive API Docs**: `http://localhost:8000/docs`
- **Alternative Docs**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

## 🧪 Testing

### API Endpoints Testing

```bash
# Register a new user
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "securepassword123"
  }'

# Login
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "securepassword123"
  }'

# Get user profile (replace TOKEN with actual JWT)
curl -H "Authorization: Bearer TOKEN" \
  http://localhost:8000/users/me

# Update user profile
curl -X PUT "http://localhost:8000/users/me" \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane Doe"}'
```

### Database Testing

```bash
# Connect to MySQL container
docker exec -it mysql mysql -u root -p

# View users table
USE mydb;
SELECT * FROM users;
```

## 📁 Project Structure

```
backend-task/
├── app/
│   ├── core/
│   │   ├── config.py          # Application configuration
│   │   ├── database.py        # Database connection & setup
│   │   ├── jwt.py            # JWT token handling
│   │   └── security.py       # Password hashing & auth
│   ├── models/
│   │   └── user_model.py     # SQLAlchemy models
│   ├── repositories/
│   │   ├── base_repository.py # Base repository (removed)
│   │   └── user_repository.py # User data access
│   ├── routes/
│   │   ├── auth_routes.py    # Authentication endpoints
│   │   └── user_routes.py    # User management endpoints
│   ├── schemas/
│   │   ├── auth_schema.py    # Auth response schemas
│   │   └── user_schema.py    # User request/response schemas
│   ├── services/
│   │   ├── auth_service.py   # Authentication business logic
│   │   └── user_service.py   # User management business logic
│   └── main.py               # FastAPI application
├── venv/                     # Virtual environment
├── docker-compose.yml        # Docker services
├── requirements.txt          # Python dependencies
├── run.sh                    # Start script
├── .env                      # Environment variables
└── README.md                 # This file
```

## 🔒 Security Features

- **Password Hashing**: bcrypt with automatic salt generation
- **JWT Tokens**: Secure, time-limited authentication tokens
- **Input Validation**: Pydantic models prevent malicious input
- **CORS Protection**: Configurable cross-origin policies
- **SQL Injection Prevention**: SQLAlchemy parameterized queries
- **Environment Variables**: Sensitive data stored securely

## 🚢 Deployment

### Production Deployment

1. **Set strong environment variables**:
   ```bash
   JWT_SECRET_KEY=your-production-secret-key-here
   MYSQL_PASSWORD=your-production-db-password
   ```

2. **Use a production ASGI server**:
   ```bash
   pip install uvicorn[standard]
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

3. **Use a reverse proxy** (nginx recommended):
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;

       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

### Docker Deployment

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes and add tests
4. Run tests: `python -m pytest` (if tests exist)
5. Commit your changes: `git commit -am 'Add your feature'`
6. Push to the branch: `git push origin feature/your-feature`
7. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

**1. Database Connection Failed**
```bash
# Check if MySQL is running
docker ps | grep mysql

# Restart MySQL
docker-compose restart mysql
```

**2. Import Errors**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**3. Port Already in Use**
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

**4. JWT Token Issues**
- Ensure `JWT_SECRET_KEY` is set in `.env`
- Check token expiration time

### Getting Help

- Check the API documentation at `/docs`
- Review server logs for error messages
- Verify database connectivity


