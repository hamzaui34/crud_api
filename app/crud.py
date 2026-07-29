from sqlalchemy.orm import Session

from app.auth import hash_password

from .models import Task, User
from .schemas import TaskCreate, UserCreate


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

def user_create(db:Session, user: UserCreate):
    existing_user= db.query(User) .filter(User.email==user.email) .first()
    
    if existing_user:
        return None
    
    print("Password received:", user.password)
    print("Type:", type(user.password))
    print("Length:", len(user.password))
    
    hashed= hash_password(user.password)
    
    new_user= User(
        email = user.email,
        hashed_password= hashed
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
  
    