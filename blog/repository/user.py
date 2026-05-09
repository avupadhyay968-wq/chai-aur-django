from .. import schemas, models, hashing
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status
hash_password = hashing.Hash().bcrypt

def create(request: schemas.User, db: Session):
    try:
        passw = request.password
        hashed_password = hash_password(passw)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc))

    new_user = models.User(name=request.name, email=request.email, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
def show(name: str, db: Session):
    users = db.query(models.User).options(joinedload(models.User.blogs)).filter(models.User.name == name).all()
    if not users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with name {name} not found")
    return users
def showall(db: Session):
    users = db.query(models.User).options(joinedload(models.User.blogs)).all()
    return users