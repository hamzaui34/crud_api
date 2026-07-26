from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import Base, engine, get_db
from app.schemas import TaskCreate, TaskUpdate

Base.metadata.create_all(bind=engine)

app= FastAPI()

tasks=[
    {
        "id": 1,
        "title": "learn fastapi",
        "completed": False
    },
    {
        "id": 2,
        "title": "learn crudapi",
        "completed": False
    }
]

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

   