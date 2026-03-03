# Machinery Management API

RESTful API for heavy machinery management using **FastAPI**, **Clean Architecture**, and **SOLID** principles.

## Features
- **Clean Architecture**: Decoupled layers (Domain, Application, Infrastructure, Presentation).
- **SOLID Principles**: Focused on Dependency Inversion and Single Responsibility.
- **Multi-Storage Support**: Automatic switching between **In-Memory** (for testing) and **PostgreSQL** (for production).
- **Generic CRUD**: Optimized code using Python Generics to handle multiple entities.
- **Complete Domain**: Supports Equipment, Maintenance, Operators, Assignments, Rental Contracts, Inspections, and Spare Parts.

## Tech Stack
- **FastAPI**: High-performance web framework.
- **SQLAlchemy**: SQL toolkit and ORM.
- **Pydantic v2**: Data validation.
- **Docker & Docker Compose**: Containerization.
- **PostgreSQL**: Relational database.

---

## Quick Start

### 1. In-Memory Mode (No setup required)
Perfect for quick testing.
```bash
# Create virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload
```
Documentation will be available at: http://localhost:8000/docs

### 2. Docker Mode (PostgreSQL)
Run everything with a single command.
```bash
docker-compose up --build
```

---

## Project Structure
- `app/domain`: Pure business logic (Entities & Repository Interfaces).
- `app/application`: Orchestration (Use Cases).
- `app/infrastructure`: External tools (Database models, Repository implementations).
- `app/presentation`: Entry points (FastAPI Routes, Pydantic Schemas).

## License
MIT
