from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import Base, engine, get_db
from app.schemas import TaskCreate, TaskUpdate, UserCreate

Base.metadata.create_all(bind=engine)

app= FastAPI()



@app.get("/")
def home():
    return {"message": "my first assignment of crud api:" }
@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    return crud.get_tasks(db)

@app.get("/tasks/{task_id}")
def get_task(task_id: int, db:Session= Depends(get_db)):
    task = crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail = "task not found")
    return task
    
        


@app.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task)


@app.put("/tasks/{task_id}")
def update_task(
     task_id: int,
    update: TaskUpdate,
    db:Session = Depends(get_db)
    ):
    task = crud.update_task(db,task_id, update.completed)
    
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    return task
   

@app.delete("/tasks/{task_id}")
def delete_task(task_id:int, db:Session=Depends(get_db)):
    task = crud.delete_task(db, task_id)
    
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    

        
    return {"message": "task deleted successfully"}     

@app.post("/register")
def register(user:UserCreate, db:Session=Depends(get_db)):
    new_user= crud.user_create(db, user)
    
    if new_user is None:
        raise HTTPException(status_code=400, detail="Email already exist")
    
    return new_user
       