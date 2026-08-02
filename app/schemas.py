from pydantic import BaseModel, EmailStr


class TaskCreate(BaseModel):
    title : str
    
class TaskUpdate(BaseModel):
    completed : bool    
    
class UserCreate(BaseModel):
    email : EmailStr
    password : str    
    
class UserLogin(BaseModel):
    email : str
    password: str    