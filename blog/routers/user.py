from fastapi import APIRouter,Depends
from typing import List
from sqlalchemy.orm import Session
from ..repository import user
from .. import schemas,databse
get_db = databse.get_db

router = APIRouter(
    tags=["users"]
)

@router.post("/user", status_code =201,response_model =schemas.ShowUser)
def create_user(request:schemas.User,db:Session=Depends(get_db)):
    return user.create(request,db)

@router.get("/userid/{name}", status_code = 202,response_model=List[schemas.ShowUser])
def get(name:str,db:Session=Depends(get_db)):
    return user.show(name,db)
@router.get("/users", status_code = 202,response_model=List[schemas.userblogs])
def get_all(db:Session=Depends(get_db)):
    return user.showall(db)
