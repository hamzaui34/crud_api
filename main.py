from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import crud
from app.auth import create_access_token, get_current_user
from app.database import Base, engine, get_db
from app.models import User
from app.schemas import TaskCreate, TaskUpdate, UserCreate, UserLogin

Base.metadata.create_all(bind=engine)

app= FastAPI()


# Home route
@app.get("/")
def home():
    return {
    "message": "Welcome to the Task Management API"
}
 
# Task routes    
@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return crud.get_tasks(db, user.id)

@app.get("/tasks/{task_id}")
def get_task(task_id: int, db:Session= Depends(get_db), user: User = Depends(get_current_user)):
    task = crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail = "Task not found")
    if task.user_id != user.id:
        raise HTTPException(status_code=403, detail= "Forbidden access")
    return task
    
        


@app.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db), current_user:User=Depends(get_current_user)):
    return crud.create_task(db, task, current_user.id)


@app.put("/tasks/{task_id}")
def update_task(
     task_id: int,
    update: TaskUpdate,
    db:Session = Depends(get_db),
    user: User= Depends(get_current_user)
    ):
    
    task = crud.get_task(db,task_id)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != user.id:
        raise HTTPException(status_code =403, detail = "Forbidden access")
    
    task = crud.update_task(db, task, update.completed)
    return task
   

@app.delete("/tasks/{task_id}")
def delete_task(task_id:int, db:Session=Depends(get_db), user: User = Depends(get_current_user)):
    task = crud.get_task(db, task_id)
    
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != user.id:
        raise HTTPException(status_code = 403, detail = "Forbidden access")

    task = crud.delete_task(db, task)    
    return {"message": "Task deleted successfully"}     

# User routes
@app.post("/register")
def register(user:UserCreate, db:Session=Depends(get_db)):
    new_user= crud.user_create(db, user)
    
    if new_user is None:
        raise HTTPException(status_code=400, detail="Email already exist")
    
    return new_user

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db:Session=Depends(get_db)):
    
    login_data = UserLogin(
        email= form_data.username,
        password = form_data.password
    )
    
    authenticated_user = crud.authenticate_user(db, login_data)
    
    if authenticated_user is None:
        raise HTTPException(status_code=401, detail="Unauthorized access")
    
    token = create_access_token(authenticated_user.id)

    
    return{
        "access_token": token,
        "token_type": "bearer"
    }
