# Backend Auth

FastAPI Authentication Backend

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## API Endpoints

- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/auth/me` - Get current user
- `GET /health` - Health check

## Features

- JWT Authentication
- Password hashing with bcrypt
- SQLAlchemy ORM
- Pydantic validation
