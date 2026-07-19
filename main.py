from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()
class TaskCreate(BaseModel):
    title: str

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
def get_tasks():
    return tasks
@app.get("/tasks/{id}")
def get_task(id: int):
    for task in tasks:
        if task["id"]==id:
            return task
        
    return {"message": "task not found"}
@app.post("/tasks")
def create_task(task: TaskCreate):

    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "completed": False
    }
    
    tasks.append(new_task)
    return new_task

class TaskUpdate(BaseModel):
    completed: bool
@app.put("/tasks/{id}")
def update_task(id: int, update: TaskUpdate):
    
    for task in tasks:
        if task["id"]==id:
            task["completed"]=update.completed
            return task
        
    return {"message": "task not found"}   

@app.delete("/tasks/{id}")
def delete_task(id: int):
    for task in tasks:
        if task["id"]==id:
            tasks.remove(task)
            return{"message": "task deleted succesfully:"}
        
    return {"message": "task not found:"}     

   