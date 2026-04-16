from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, Annotated

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True 

class PostCreate(PostBase):
    pass

class UserOut(BaseModel): #this ensures the structure of response that user will get
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True

#structure the sending data to user
class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: UserOut
    
    class Config: 
        orm_mode = True #as above is SQlalchemy model and we need to convert it into pydantic model by using pydantic

class PostOut(BaseModel):
    Post: Post
    votes: int

    class Config: 
        orm_mode = True


class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None

class Vote(BaseModel):
    post_id: int
    dir: Annotated[int, Field(ge = 0, le = 1)]

