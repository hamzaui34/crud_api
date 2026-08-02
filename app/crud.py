from sqlalchemy.orm import Session

from app.auth import hash_password, verify_password

from .models import Task, User
from .schemas import TaskCreate, UserCreate, UserLogin


def create_task(db: Session, task: TaskCreate, user_id:int):
    new_task= Task(
        title= task.title,
        completed = False,
        user_id=user_id
    )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return new_task

def get_tasks(db: Session, user_id:int):
    return db.query(Task).filter(Task.user_id == user_id).order_by(Task.id).all()

def get_task(db: Session, task_id: int):
    return db.query(Task) .filter(Task.id == task_id) .first()

def update_task(db:Session, task: Task, completed: bool):

    
    task.completed= completed
    
    db.commit()
    db.refresh(task)
    
    return task

def delete_task(db:Session, task: Task):

    
    db.delete(task)
    db.commit()
    return task

def user_create(db:Session, user: UserCreate):
    user_in_db= db.query(User) .filter(User.email==user.email) .first()
    
    if user_in_db:
        return None

    hashed_password = hash_password(user.password)
    
    new_user= User(
        email = user.email,
        hashed_password= hashed_password
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def authenticate_user(db: Session, user: UserLogin):
    user_in_db= db.query(User) .filter(User.email==user.email) .first() 
    if not user_in_db:
        return None 

    
    if not verify_password(
        user.password,
        user_in_db.hashed_password
        ):
        return None
    
    return user_in_db

