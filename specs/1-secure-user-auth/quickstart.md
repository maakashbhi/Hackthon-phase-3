# Quickstart Guide: Secure User Authentication

## Overview
This guide provides instructions for setting up and running the secure user authentication feature for the Todo web app.

## Prerequisites
- Python 3.11+
- Node.js 18+ (for frontend development)
- PostgreSQL (or Neon serverless PostgreSQL account)
- Environment variables configured (DATABASE_URL, JWT_SECRET_KEY)

## Setup Instructions

### 1. Clone and Navigate to Project
```bash
git clone <repository-url>
cd <project-directory>
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="postgresql://username:password@host:port/database_name"
export JWT_SECRET_KEY="your-super-secret-jwt-key-here"
export JWT_ALGORITHM="HS256"
export JWT_EXPIRATION_MINUTES=30
```

### 3. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
# or
yarn install

# Set environment variables
# Create .env.local file with:
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

### 4. Database Setup
```bash
# From the backend directory with activated virtual environment
python -m src.database.init_db
```

### 5. Running the Applications

#### Backend (API Server)
```bash
# From the backend directory
uvicorn src.main:app --reload --port 8000
```

#### Frontend (Development Server)
```bash
# From the frontend directory
npm run dev
# or
yarn dev
```

## API Endpoints

### Authentication
- `POST /auth/signup` - Register a new user
- `POST /auth/login` - Authenticate user and get JWT
- `POST /auth/logout` - Invalidate current session

### Protected Todo Operations
- `GET /todos` - Get current user's todos
- `POST /todos` - Create a new todo
- `GET /todos/{id}` - Get a specific todo
- `PUT /todos/{id}` - Update a specific todo
- `DELETE /todos/{id}` - Delete a specific todo

## Testing the Authentication Flow

### 1. User Registration
```bash
curl -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "SecurePassword123!"}'
```

### 2. User Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "SecurePassword123!"}'
```

### 3. Access Protected Resource (with JWT)
```bash
curl -X GET http://localhost:8000/todos \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"
```

## Environment Variables

### Backend
- `DATABASE_URL`: PostgreSQL connection string
- `JWT_SECRET_KEY`: Secret key for signing JWT tokens
- `JWT_ALGORITHM`: Algorithm for JWT signing (default: HS256)
- `JWT_EXPIRATION_MINUTES`: Token expiration time in minutes (default: 30)

### Frontend
- `NEXT_PUBLIC_API_BASE_URL`: Base URL for API requests

## Troubleshooting

### Common Issues
1. **Database Connection Error**: Verify DATABASE_URL is correctly set
2. **JWT Validation Error**: Ensure JWT_SECRET_KEY matches between frontend and backend
3. **CORS Error**: Check that frontend origin is allowed in backend CORS settings

### Resetting the Database
```bash
# From the backend directory
python -m src.database.reset_db
```

## Security Notes
- Never expose JWT_SECRET_KEY in frontend code
- Use HTTPS in production to protect JWT tokens in transit
- Store JWT in httpOnly cookies to prevent XSS attacks
- Implement proper rate limiting to prevent brute-force attacks