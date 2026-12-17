# Streaming API Service

A containerized backend service built using FastAPI, PostgreSQL, SQLAlchemy, and Docker. The application provides REST APIs for generation history, asynchronous streaming responses, and Server-Sent Events (SSE).

## Features

- REST APIs with FastAPI
- Request and response validation using Pydantic
- Asynchronous response streaming
- Server-Sent Events (SSE)
- PostgreSQL integration using SQLAlchemy
- CRUD operations for generation history
- Pagination
- Structured logging
- Docker and Docker Compose
- Automated API tests using Pytest

## Tech Stack

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- PostgreSQL
- Docker
- Pytest

## Project Structure

```text
streaming-api-service/
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   └── main.py
├── tests/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
└── .gitignore
```

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Run the application

```bash
docker compose up --build -d
```

### Check application health

```bash
curl http://localhost:8000/health
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/generate` | Create a generation |
| GET | `/generations` | Get generation history |
| GET | `/generations/{id}` | Get generation by ID |
| DELETE | `/generations/{id}` | Delete a generation |
| GET | `/stream` | Stream a response |
| GET | `/events` | Server-Sent Events |

## Run Tests

```bash
python -m pytest -v
```

## Stop the application

```bash
docker compose down
```

PostgreSQL data is persisted using a Docker named volume.