# 📌 Task Management API

A secure Task Management REST API built with **FastAPI**, **SQLAlchemy**, **SQLite**, and **JWT Authentication**.

This project allows users to register, log in, and manage their personal tasks securely.

---

# 🚀 Features

- User Registration
- User Login
- Password Hashing (bcrypt)
- JWT Authentication
- OAuth2 Swagger Authorization
- Create Tasks
- View All Personal Tasks
- View Single Task
- Update Task
- Delete Task
- User Authorization (Users can only access their own tasks)

---

# 🛠 Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Passlib (bcrypt)
- Python-Jose (JWT)
- Uvicorn
- Swagger UI

---

# 📂 Project Structure

```
app/
│
├── auth.py
├── crud.py
├── database.py
├── models.py
├── schemas.py
├── main.py
│
.env
requirements.txt
README.md
```

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/task-management-api.git
```

Go inside the project

```bash
cd task-management-api
```

Create virtual environment

```bash
python -m venv .venv
```

Activate virtual environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
uvicorn app.main:app --reload
```

---

# 📖 API Documentation

After starting the server, visit

```
http://127.0.0.1:8000/docs
```

Swagger UI provides interactive API testing.

---

# 🔐 Authentication

The API uses JWT Authentication.

Workflow:

1. Register
2. Login
3. Click **Authorize** in Swagger
4. Paste the JWT token
5. Access protected endpoints

---

# 📋 Available Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /register | Register new user |
| POST | /login | Login user |
| GET | /tasks | Get all user tasks |
| GET | /tasks/{id} | Get single task |
| POST | /tasks | Create task |
| PUT | /tasks/{id} | Update task |
| DELETE | /tasks/{id} | Delete task |

---

# 📚 Learning Objectives

This project demonstrates:

- REST API Development
- FastAPI
- Dependency Injection
- SQLAlchemy ORM
- JWT Authentication
- Authorization
- CRUD Operations
- Clean Project Structure
- API Documentation

---

# 👨‍💻 Author

Muhammad Hamza

BS Computer Science Student

Built as part of the FlyRank Backend AI Engineering Internship.