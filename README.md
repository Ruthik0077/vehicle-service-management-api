# Vehicle Service Management API

A portfolio-ready backend for managing customer vehicles and automotive service appointments. Built with FastAPI, SQLAlchemy, PostgreSQL, JWT authentication, and Docker.

## Features

- Customer registration and JWT-based login
- Secure password hashing with Argon2
- Vehicle registration, listing, and deletion
- Service appointment creation, listing, and cancellation
- Staff-only booking administration and status updates
- PostgreSQL production setup and SQLite development fallback
- Automatic Swagger and ReDoc API documentation
- Docker Compose development environment
- Automated tests for authentication, vehicles, and booking workflows

## Architecture

```text
Client -> FastAPI routes -> authentication/authorization -> SQLAlchemy -> PostgreSQL
```

The code is separated into API routes, dependency injection, configuration, ORM models, Pydantic schemas, and security utilities.

## Run with Docker

1. Copy the environment template:

   ```bash
   cp .env.example .env
   ```

2. Replace `SECRET_KEY` in `.env` with a secure random value.

3. Start the API and PostgreSQL:

   ```bash
   docker compose up --build
   ```

4. Open Swagger UI at `http://localhost:8000/docs`.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

Without a `DATABASE_URL`, the application uses a local SQLite database. For PostgreSQL, create `.env` from `.env.example`.

## Test

```bash
pytest -q
```

## Main endpoints

| Method | Endpoint | Access | Purpose |
| --- | --- | --- | --- |
| POST | `/api/v1/auth/register` | Public | Create customer account |
| POST | `/api/v1/auth/login` | Public | Obtain access token |
| POST | `/api/v1/vehicles` | Customer | Register vehicle |
| GET | `/api/v1/vehicles` | Customer | List owned vehicles |
| POST | `/api/v1/bookings` | Customer | Request appointment |
| GET | `/api/v1/bookings/me` | Customer | List own appointments |
| PATCH | `/api/v1/bookings/{id}/cancel` | Customer | Cancel appointment |
| GET | `/api/v1/bookings` | Staff | View/filter all appointments |
| PATCH | `/api/v1/bookings/{id}/status` | Staff | Update appointment status |

## Creating a staff user

The public registration endpoint creates customer accounts. In a production system, staff roles should be assigned through a protected administrative workflow. For a local demonstration, update the user's `is_staff` field directly in the database.

## Future improvements

- Alembic migration scripts and CI pipeline
- Service-center and technician scheduling models
- Email/SMS appointment notifications
- Pagination, audit logging, and rate limiting
- Deployment to a managed PostgreSQL and container platform

