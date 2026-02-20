# Movie Watchlist Tracker API

A production-ready REST API for managing personal movie watchlists, built with FastAPI following the ArchiPy layered architecture pattern.

## Features

- 🔐 **JWT Authentication** - Secure user registration, login, and token refresh
- 🎬 **Movie Management** - Full CRUD operations for movie watchlists
- ⭐ **Rating System** - Rate watched movies (1-5 stars)
- 📊 **Statistics** - View viewing habits and movie statistics
- 🧪 **BDD Testing** - Comprehensive test coverage with Behave
- 🐳 **Docker Support** - Easy deployment with Docker Compose
- 🏗️ **Clean Architecture** - Layered architecture with dependency injection

## Architecture

This project follows the **ArchiPy** layered architecture pattern:

```
┌─────────────────────────────────────────────────────────────┐
│                      Controllers Layer                        │
│              (FastAPI Routers / REST DTOs)                    │
└───────────────────────┬───────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                      Business Logic Layer                     │
│              (Domain DTOs / Business Rules)                  │
└───────────────────────┬───────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                      Repository Layer                          │
│         (Repository DTOs / Data Access Abstraction)           │
└───────────────────────┬───────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                      Adapter Layer                            │
│              (PostgreSQL Adapters / SQLAlchemy)              │
└─────────────────────────────────────────────────────────────┘
```

### Key Design Patterns

- **Repository Pattern** - Abstracts data access logic
- **Dependency Injection** - Using `dependency-injector` for clean wiring
- **DTO Pattern** - Separate DTOs at each layer boundary
- **Adapter Pattern** - Database adapters for repository implementations

## Project Structure

```
movie-watchlist-api/
├── src/
│   ├── configs/              # Configuration & DI container
│   │   ├── containers.py
│   │   ├── dispatcher.py
│   │   └── runtime_config.py
│   ├── controllers/         # API endpoints
│   │   ├── auth/v1/
│   │   └── movie/v1/
│   ├── logics/               # Business logic
│   │   ├── auth/
│   │   └── movie/
│   ├── models/
│   │   ├── dtos/            # Data Transfer Objects
│   │   ├── entities/        # SQLAlchemy models
│   │   └── types/           # Enums
│   ├── repositories/         # Data access
│   │   ├── auth/
│   │   └── movie/
│   └── utils/               # Utilities (JWT, password, etc.)
├── migrations/               # Alembic migrations
├── features/                 # BDD tests (Behave)
│   ├── authentication.feature
│   ├── movie_management.feature
│   ├── movie_rating.feature
│   └── steps/
├── manage.py                # Application entry point
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```

## Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Docker & Docker Compose (optional)

### Setup

1. **Clone and install dependencies:**

```bash
git clone <repository-url>
cd movie-watchlist-api
make setup && make install-dev
```

2. **Configure environment:**

```bash
cp .env.example .env
# Edit .env with your database credentials
```

3. **Run migrations:**

```bash
make upgrade
```

4. **Start the server:**

```bash
make run
```

The API will be available at `http://localhost:8000`

### Docker Setup

```bash
docker-compose up -d
```

This will start:
- PostgreSQL database (port 5432)
- Redis (port 6379)
- API server (port 8000)

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

## API Endpoints

### Authentication

- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get tokens
- `POST /api/v1/auth/refresh` - Refresh access token
- `GET /api/v1/auth/me` - Get current user info

### Movies

- `POST /api/v1/movies` - Create a movie
- `GET /api/v1/movies` - List movies (with filters)
- `GET /api/v1/movies/{id}` - Get movie details
- `PUT /api/v1/movies/{id}` - Update a movie
- `PATCH /api/v1/movies/{id}/status` - Change watch status
- `PATCH /api/v1/movies/{id}/rating` - Rate a movie
- `DELETE /api/v1/movies/{id}` - Delete a movie
- `GET /api/v1/movies/stats` - Get viewing statistics

### Example Requests

**Register:**
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "username": "user", "password": "password123"}'
```

**Login:**
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password123"}'
```

**Create Movie:**
```bash
curl -X POST http://localhost:8000/api/v1/movies \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{"title": "The Matrix", "genre": "Sci-Fi", "status": "want_to_watch"}'
```

## Database Schema

### Users Table
- `id` (UUID, PK)
- `email` (String, unique, indexed)
- `username` (String, unique, indexed)
- `hashed_password` (String)
- `is_active` (Boolean)
- `created_at`, `updated_at` (DateTime)

### Movies Table
- `id` (UUID, PK)
- `user_id` (UUID, FK, indexed)
- `title` (String)
- `genre` (String, indexed)
- `director` (String)
- `year` (Integer)
- `description` (Text)
- `status` (String) - want_to_watch, watching, watched, dropped
- `rating` (Float, 1-5)
- `is_deleted` (Boolean) - Soft delete
- `created_at` (DateTime, indexed)
- `updated_at` (DateTime)

### Indexes

Optimized indexes for common query patterns:
- `idx_users_email` - Fast email lookups
- `idx_users_username` - Fast username lookups
- `idx_movies_user_status` - Composite index for user's movies by status
- `idx_movies_user_created` - Composite index for user's movies by creation date
- `idx_movies_genre` - Genre filtering
- `idx_movies_created_at` - Sorting by date

## Testing

### Run BDD Tests

```bash
behave features/
```

The test suite includes **15+ scenarios** covering:
- User authentication flows
- Movie CRUD operations
- Rating system
- Edge cases and error handling

### Run Unit Tests

```bash
pytest tests/ -v
```

## Development

### Code Quality

```bash
# Format code
make format

# Lint code
make lint
```

### Database Migrations

```bash
# Create a new migration
make migrate msg="description"

# Apply migrations
make upgrade

# Rollback migration
make downgrade
```

## Security Features

- **JWT Tokens**: Access tokens (15 min) and refresh tokens (7 days)
- **Password Hashing**: Bcrypt with salt
- **Authorization**: User-scoped movie access
- **Input Validation**: Pydantic models for all inputs
- **Error Handling**: Custom exceptions with proper HTTP status codes

## Performance Optimizations

- **Database Indexing**: Strategic indexes for common queries
- **Connection Pooling**: SQLAlchemy async connection pool
- **Query Optimization**: Eager loading, selective field queries
- **Soft Delete**: Efficient deletion without data loss
- **Async Operations**: All database operations are async

## Best Practices Implemented

✅ **Layered Architecture** - Clear separation of concerns  
✅ **Dependency Injection** - Testable and maintainable code  
✅ **Type Hints** - Full type coverage  
✅ **DTOs at Boundaries** - Clean API contracts  
✅ **Error Handling** - Custom exceptions with proper mapping  
✅ **Async/Await** - Non-blocking database operations  
✅ **Database Indexing** - Optimized query performance  
✅ **Soft Delete** - Data preservation  
✅ **BDD Testing** - Behavior-driven test coverage  

## License

MIT License

## Author


