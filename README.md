# FastAPI CRUD API

This is my first backend CRUD API built using **FastAPI** as part of my **FlyRank Backend AI Engineering** assignment.

## Features

- Create a task
- Read all tasks
- Read a specific task
- Update a task
- Delete a task

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get a specific task |
| POST | `/tasks` | Create a new task |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the server:

```bash
uvicorn main:app --reload
```

Open the Swagger documentation:

```
http://127.0.0.1:8000/docs
```

## Author

**Muhammad Hamza**

BS Computer Science Student

GitHub: https://github.com/hamzaui34