# Backend Implementation - FastAPI with MongoDB

## Project Overview

A secure FastAPI backend providing RESTful APIs for user authentication, profile management, and account operations with JWT token-based security.

## Features Implemented

### ✅ Task #1: Secure Backend APIs

#### Authentication Endpoints
- **POST `/auth/register`**
  - User registration with email and password
  - Duplicate email validation
  - Password hashing with bcrypt
  - JWT token generation
  - Returns: `{access_token, token_type, user}`

- **POST `/auth/login`**
  - Email and password validation
  - Secure password verification
  - JWT token generation with 24-hour expiry
  - Returns: `{access_token, token_type, user}`

#### User Management Endpoints
- **GET `/users/me`**
  - Retrieve current user profile
  - Requires JWT authentication
  - Returns: `{id, email, name, createdAt, updatedAt}`

- **PUT `/users/me`**
  - Update user profile information
  - Requires JWT authentication
  - Supports: first_name, last_name, bio
  - Validation on all fields
  - Returns: Updated user object

### ✅ Security Features
- JWT Token-based authentication
- Password hashing with bcrypt (12-round salt)
- CORS support with configurable origins
- Input validation for all endpoints
- Error handling with appropriate HTTP status codes
- Token expiration (24 hours)

## Project Structure

```
backend-task/
├── app/
│   ├── __init__.py                 # Package initialization
│   ├── main.py                     # FastAPI application entry point
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py               # Environment configuration
│   │   ├── database.py             # MongoDB connection
│   │   ├── jwt.py                  # JWT token handling
│   │   └── security.py             # Password hashing utilities
│   ├── models/
│   │   ├── __init__.py
│   │   ├── common.py               # Common Pydantic models
│   │   └── user_model.py           # User data model
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── base_repository.py      # Base repository class
│   │   └── user_repository.py      # User CRUD operations
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth_routes.py          # Authentication endpoints
│   │   └── user_routes.py          # User management endpoints
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── auth_schema.py          # Auth request/response models
│   │   └── user_schema.py          # User request/response models
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py         # Authentication business logic
│   │   └── user_service.py         # User management logic
│   └── utils/                      # Utility functions (expandable)
├── requirements.txt                # Python dependencies
├── docker-compose.yml              # Docker configuration for MongoDB
├── README.md                       # Backend README
└── .env.example                    # Environment variables template
```

## Core Modules

### Core Configuration

#### `core/config.py`
- Environment variable management
- Database configuration
- JWT settings (secret key, algorithm, expiration)
- CORS configuration
- **Key Settings:**
  - MongoDB URI
  - JWT secret and algorithm (HS256)
  - Token expiration (24 hours)

#### `core/database.py`
- MongoDB connection using Motor (async driver)
- Database and collection initialization
- Connection lifecycle management
- **Collections:**
  - `users` - Stores user documents

#### `core/jwt.py`
- JWT token creation and validation
- Token payload structure
- Claims: `sub` (user_id), `exp` (expiration)
- **Functions:**
  - `create_access_token(data)` - Generate JWT
  - `verify_token(token)` - Validate and decode JWT

#### `core/security.py`
- Password hashing using bcrypt
- Password verification
- 12-round salt for hashing
- **Functions:**
  - `hash_password(password)` - Hash plaintext password
  - `verify_password(plain, hashed)` - Verify password

### Data Models

#### `models/common.py`
- `PyObjectId` - Custom Pydantic type for MongoDB ObjectId
- Serialization/deserialization for ObjectId fields

#### `models/user_model.py`
- `User` Pydantic model
- **Fields:**
  - `id: PyObjectId` - MongoDB _id
  - `email: str` - Unique email address
  - `hashed_password: str` - Bcrypt-hashed password
  - `first_name: Optional[str]` - User first name
  - `last_name: Optional[str]` - User last name
  - `bio: Optional[str]` - User biography
  - `is_active: bool` - Account status
  - `created_at: datetime` - Creation timestamp
  - `updated_at: datetime` - Last update timestamp
- **Configuration:**
  - JSON schema with example data
  - Field validation via Pydantic validators

### Repository Pattern

#### `repositories/base_repository.py`
- Abstract base repository class
- Generic CRUD operations
- Database abstraction layer
- Methods: create, read, update, delete, find

#### `repositories/user_repository.py`
- User-specific database operations
- **Methods:**
  - `create_user(user_data)` - Insert new user
  - `get_user_by_email(email)` - Find user by email
  - `get_user_by_id(user_id)` - Find user by ID
  - `update_user(user_id, update_data)` - Update user fields
  - `delete_user(user_id)` - Remove user

### Business Logic (Services)

#### `services/auth_service.py`
- Authentication business logic
- **Methods:**
  - `register_user(email, password)`
    - Validate email format
    - Check for duplicate email
    - Hash password with bcrypt
    - Create user document
    - Return JWT token and user
  
  - `login_user(email, password)`
    - Find user by email
    - Verify password hash
    - Generate JWT token
    - Return token and user

#### `services/user_service.py`
- User profile management
- **Methods:**
  - `get_user_profile(user_id)`
    - Retrieve user by ID
    - Handle not found errors
  
  - `update_user_profile(user_id, update_data)`
    - Validate input data
    - Update user fields
    - Return updated user

### Request/Response Schemas

#### `schemas/auth_schema.py`
- `SignupRequest` - Email and password
- `LoginRequest` - Credentials
- `TokenResponse` - JWT and user info
- **Validation:**
  - Email format validation
  - Password minimum length (8 characters)

#### `schemas/user_schema.py`
- `UserResponse` - User profile data
- `UpdateUserRequest` - Profile update data
- Field validation and optional fields

### API Routes

#### `routes/auth_routes.py`
```python
@router.post("/auth/register", response_model=TokenResponse)
async def register(request: SignupRequest) -> dict
# Create new user account

@router.post("/auth/login", response_model=TokenResponse)
async def login(request: LoginRequest) -> dict
# Authenticate and issue token
```

#### `routes/user_routes.py`
```python
@router.get("/users/me", response_model=UserResponse)
async def get_current_user(current_user = Depends(get_current_user))
# Retrieve authenticated user profile

@router.put("/users/me", response_model=UserResponse)
async def update_user(request: UpdateUserRequest, current_user = Depends(get_current_user))
# Update user profile
```

### Main Application

#### `main.py`
- FastAPI application setup
- Route registration (auth, user routes)
- CORS middleware configuration
- Lifespan event handlers (startup, shutdown)
- Root health check endpoint

## Database Schema

### Users Collection
```json
{
  "_id": ObjectId,
  "email": "user@example.com",
  "hashed_password": "$2b$12$...",
  "first_name": "John",
  "last_name": "Doe",
  "bio": "Software developer",
  "is_active": true,
  "created_at": ISODate("2024-11-28T..."),
  "updated_at": ISODate("2024-11-28T...")
}
```

**Indexes:**
- Email: Unique index for fast lookup

## API Endpoints Reference

### Authentication

#### Register User
```bash
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securePassword123"
}

Response (201):
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "first_name": null,
    "last_name": null,
    "created_at": "2024-11-28T12:00:00"
  }
}
```

#### Login User
```bash
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securePassword123"
}

Response (200):
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe"
  }
}
```

### User Management

#### Get Current User Profile
```bash
GET /users/me
Authorization: Bearer <token>

Response (200):
{
  "id": "507f1f77bcf86cd799439011",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "bio": "Software developer",
  "created_at": "2024-11-28T12:00:00",
  "updated_at": "2024-11-28T12:30:00"
}
```

#### Update User Profile
```bash
PUT /users/me
Authorization: Bearer <token>
Content-Type: application/json

{
  "first_name": "Jane",
  "last_name": "Smith",
  "bio": "Updated bio"
}

Response (200):
{
  "id": "507f1f77bcf86cd799439011",
  "email": "user@example.com",
  "first_name": "Jane",
  "last_name": "Smith",
  "bio": "Updated bio",
  "updated_at": "2024-11-28T13:00:00"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid email format"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid credentials"
}
```

### 404 Not Found
```json
{
  "detail": "User not found"
}
```

### 409 Conflict
```json
{
  "detail": "Email already exists"
}
```

## Technologies Used

- **Framework:** FastAPI 0.104.1
- **Language:** Python 3.10+
- **Database:** MongoDB 7.0
- **Driver:** Motor (Async MongoDB driver)
- **Authentication:** JWT (PyJWT)
- **Password Security:** bcrypt
- **HTTP Server:** Uvicorn
- **CORS:** FastAPI CORS middleware

## Dependencies

### Core
```
fastapi==0.104.1
uvicorn==0.24.0
python-dotenv==1.0.0
pydantic==2.5.0
pydantic[email]==2.5.0
```

### Database
```
motor==3.3.2
pymongo==4.6.0
```

### Security & Authentication
```
PyJWT==2.8.1
bcrypt==4.1.1
python-multipart==0.0.6
```

### Development
```
pytest==7.4.3
httpx==0.25.2
```

## Setup Instructions

### Prerequisites
- Python 3.10+
- MongoDB 7.0 (local or remote)
- Docker (optional, for MongoDB container)

### Installation

1. **Navigate to backend directory:**
```bash
cd backend-task
```

2. **Create virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Environment variables (`.env`):**
```
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=auth_db
JWT_SECRET_KEY=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24
FRONTEND_URL=http://localhost:3000
```

6. **Option A: Start MongoDB with Docker**
```bash
docker-compose up -d
```

6. **Option B: Use MongoDB Atlas**
   - Update `MONGODB_URL` in `.env` with your MongoDB Atlas connection string

7. **Run the server:**
```bash
uvicorn app.main:app --reload
```

8. **Access API documentation:**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## Development Workflow

### Run Server with Auto-reload
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Run Tests
```bash
pytest tests/ -v
```

### Check Code Quality
```bash
pylint app/
mypy app/
```

### MongoDB Operations

#### Using MongoDB CLI
```bash
# Connect to MongoDB
mongosh "mongodb://localhost:27017"

# Select database
use auth_db

# View collections
show collections

# View users
db.users.find().pretty()
```

## Security Best Practices

1. **Password Hashing**
   - Bcrypt with 12-round salt
   - Never store plaintext passwords
   - Hashes compared using constant-time function

2. **JWT Tokens**
   - 24-hour expiration
   - Secret key kept in environment variables
   - HS256 algorithm for signing

3. **Input Validation**
   - Email format validation
   - Password length requirements (8+ characters)
   - SQL injection prevention (using Motor ORM)

4. **CORS Configuration**
   - Whitelist specific origins in production
   - Credentials allowed only from trusted sources

5. **Database Security**
   - MongoDB connection string in .env
   - No credentials in source code
   - Unique index on email field

6. **Error Handling**
   - Generic error messages to prevent information leakage
   - Detailed logging for debugging
   - Proper HTTP status codes

## Production Deployment

### Docker Deployment
```bash
docker build -t auth-backend .
docker run -p 8000:8000 --env-file .env auth-backend
```

### Environment Configuration
```bash
# Production .env
MONGODB_URL=mongodb+srv://user:pass@cluster.mongodb.net/auth_db
JWT_SECRET_KEY=your-long-random-secret-key-minimum-32-chars
FRONTEND_URL=https://yourdomain.com
```

### Performance Optimization
1. Add caching for frequently accessed user profiles
2. Implement database connection pooling
3. Use Redis for token blacklisting
4. Add rate limiting to prevent abuse

### Monitoring
```bash
# Monitor MongoDB connections
db.serverStatus().connections

# Check slow queries
db.setProfilingLevel(1)
```

## Testing

### Unit Tests
```bash
pytest tests/unit/ -v
```

### Integration Tests
```bash
pytest tests/integration/ -v
```

### End-to-End Tests
```bash
pytest tests/e2e/ -v
```

### Example Test
```python
def test_user_registration(client):
    response = client.post("/auth/register", json={
        "email": "test@example.com",
        "password": "securePassword123"
    })
    assert response.status_code == 201
    assert "access_token" in response.json()
```

## Design Decisions

### 1. Repository Pattern
- **Reason:** Abstracts database operations for easier testing
- **Benefit:** Database-agnostic code, easy to mock
- **Trade-off:** Extra abstraction layer

### 2. Service Layer
- **Reason:** Separates business logic from routes
- **Benefit:** Reusable business logic, testable
- **Trade-off:** Additional layer of indirection

### 3. JWT Over Sessions
- **Reason:** Stateless authentication
- **Benefit:** Scalable, works with microservices
- **Trade-off:** Cannot revoke tokens until expiry

### 4. Pydantic Models
- **Reason:** Runtime validation and documentation
- **Benefit:** Type safety, automatic API documentation
- **Trade-off:** Validation overhead

### 5. Motor (Async Driver)
- **Reason:** Non-blocking database operations
- **Benefit:** Better performance under load
- **Trade-off:** Async/await complexity

## Troubleshooting

### MongoDB Connection Error
```
ERROR: Connection refused
SOLUTION: Ensure MongoDB is running (docker-compose up -d)
```

### JWT Token Invalid
```
ERROR: Invalid token signature
SOLUTION: Ensure JWT_SECRET_KEY is consistent across restarts
```

### Port Already in Use
```
ERROR: Address already in use: ('127.0.0.1', 8000)
SOLUTION: Use different port: uvicorn app.main:app --port 8001
```

## Future Enhancements

1. **Email Verification**
   - Send verification email on signup
   - Verify email before account activation

2. **Password Reset**
   - Reset password via email link
   - Time-limited reset tokens

3. **Two-Factor Authentication**
   - TOTP support (Google Authenticator)
   - SMS/Email based 2FA

4. **Social Authentication**
   - OAuth2 with Google/GitHub
   - Federated authentication

5. **Rate Limiting**
   - Prevent brute force attacks
   - API rate limits per user

6. **Audit Logging**
   - Track all user actions
   - Security event logging

7. **Search & Filtering**
   - User search functionality
   - Advanced filtering options

## Support & Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Motor Documentation](https://motor.readthedocs.io)
- [JWT Documentation](https://pyjwt.readthedocs.io)
- [Bcrypt Documentation](https://github.com/pyca/bcrypt)

---

**Implementation Date:** November 28, 2024
**Version:** 1.0.0
**Status:** Complete ✅
