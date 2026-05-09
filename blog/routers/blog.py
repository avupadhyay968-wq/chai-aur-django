from fastapi import APIRouter,Depends
from typing import List
from sqlalchemy.orm import Session
from .. import schemas,databse
from ..repository import blog
from ..oauth2 import get_current_user

get_db = databse.get_db 





router = APIRouter(
    prefix= "/blog",
    tags=["blogs"],
)


@router.post("/post", status_code=201)
def posting(request: schemas.Blog, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return blog.create(request, db, current_user)

# @app.get("/get", status_code = 202)
# def get( title:str,db:Session=Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.title ==title ).all()
#     return blog
@router.get("/get/{id}", status_code=200, response_model=schemas.ShowBlog)
def get(id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return blog.get(id, db, current_user)

@router.delete("/delete/{id}", status_code=204)
def delete(id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return blog.delete(id, db, current_user)

@router.put("/update/{id}", status_code=200, response_model=schemas.Blognew)
def update(id: int, request: schemas.Blog, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return blog.update(id, request, db, current_user)    
