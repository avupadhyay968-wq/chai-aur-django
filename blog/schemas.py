from pydantic import BaseModel
from typing import List



 
class Blog(BaseModel):
    title: str
    body: str
    
class Blognew(Blog):
    class Config:
        from_attributes = True

class User(BaseModel):
    name: str
    email: str
    password: str
class userblogs(BaseModel):
    name :str
    email:str
    class Config:
        from_attributes = True
class ShowUser(BaseModel):
    name: str
    email: str
    blogs: List[Blognew]
    class Config:
        from_attributes = True
    
class ShowBlog(BaseModel):
    title: str
    body: str
    creator: userblogs
    class Config:
        from_attributes = True

class Login(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: str | None = None
