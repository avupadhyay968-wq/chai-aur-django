from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
from sqlalchemy.orm import Session
from .. import databse,models
from ..hashing import Hash
from fastapi.security import OAuth2PasswordRequestForm
from ..token import create_access_token




verify_password = Hash().verify

router = APIRouter(
    prefix="/authentication",  
    tags=["authentication"] 
)

@router.post("/login")
async def login(request: OAuth2PasswordRequestForm = Depends(), db:Session = Depends(databse.get_db)):
    user = db.query(models.User).filter(models.User.email == request.username).first()
    if not user or not verify_password(request.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

