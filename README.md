# Task Manager API

A RESTful Task Manager API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Docker**.

This project demonstrates complete CRUD (Create, Read, Update, Delete) operations while following a clean backend architecture using FastAPI.

---

## Features

- Create tasks
- Retrieve all tasks
- Retrieve a task by ID
- Update task completion status
- Delete tasks
- PostgreSQL database persistence
- Dockerized PostgreSQL
- SQLAlchemy ORM
- Pydantic request validation
- Interactive Swagger API documentation

---

## Project Structure

```
tasks_api/
│
├── app/
│   ├── crud.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
│
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── main.py
```

---

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Pydantic
- Uvicorn

---

## Database

This project uses a PostgreSQL database running inside a Docker container.

The database connection is configured using environment variables.

Example:

```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@127.0.0.1:5432/task_manager
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@127.0.0.1:5432/task_manager
```

Start PostgreSQL Docker container.

Run the application

```bash
uvicorn main:app --reload
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Available Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | /tasks | Retrieve all tasks |
| GET | /tasks/{id} | Retrieve a task |
| POST | /tasks | Create a task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

---

## Environment Variables

```
DATABASE_URL
```

---

## What I Learned

During this project I learned:

- FastAPI architecture
- CRUD operations
- SQLAlchemy ORM
- PostgreSQL integration
- Docker containers
- Database sessions
- Pydantic validation
- Environment variables
- REST API development
- API testing using Swagger UI

---

## Future Improvements

- User Authentication
- JWT Tokens
- Search Tasks
- Pagination
- Task Categories
- Deployment on Render/Railway

---

## Author

Muhammad Hamza

Backend AI Engineering Intern

FlyRank