from sqlalchemy.orm import Session

from .models import Task
from .schemas import TaskCreate


def create_task(db: Session, task: TaskCreate):
    new_task= Task(
        title= task.title,
        completed = False
    )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return new_task

def get_tasks(db: Session):
    return db.query(Task).order_by(Task.id) .all()

def get_task(db: Session, task_id: int):
    return db.query(Task) .filter(Task.id == task_id) .first()

def update_task(db:Session, task_id: int, completed: bool):
    task = db.query(Task).filter(Task.id == task_id) .first()
    
    if not task:
        return None
    
    task.completed= completed
    
    db.commit()
    db.refresh(task)
    
    return task

def delete_task(db:Session, task_id: int):
    task= db.query(Task) .filter(Task.id ==task_id) .first()
    
    if not task:
        return None
    
    db.delete(task)
    db.commit()
    return {"message": "task deleted succesfully"}