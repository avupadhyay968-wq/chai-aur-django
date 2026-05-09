
from sqlalchemy.orm import Session
from fastapi import HTTPException
from .. import schemas, models




def create(request: schemas.Blog, db: Session, current_user):
    new_blog = models.Blog(title=request.title, body=request.body, user_id=current_user.id)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def get(id: int ,db: Session, current_user):
    blog_obj = db.query(models.Blog).filter(models.Blog.user_id == current_user.id).order_by(models.Blog.id).all()
    try:
        if id <= 0:
            return {"error": "Please enter an ID starting from 1"}
        if not blog_obj:
            raise HTTPException(status_code=404, detail=f"Blog with id {id} not found")
        return blog_obj[id - 1]
    except IndexError:
        return {"error": f"You only have {len(blog_obj)} blogs. Index {id} not found."}
    

def delete(id: int, db: Session, current_user):
    blog_obj = db.query(models.Blog).filter(models.Blog.id == id).first()
    
    if not blog_obj:
        raise HTTPException(status_code=404, detail="Blog not found")
    if blog_obj.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this blog")
    db.delete(blog_obj)
    db.commit()
    return {"message": "Blog deleted successfully"}      

def update(id: int, request: schemas.Blog, db: Session, current_user):
    blog_obj = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog_obj:
        raise HTTPException(status_code=404, detail="Blog not found")
    if blog_obj.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this blog")
    blog_obj.title = request.title
    blog_obj.body = request.body
    db.commit()
    db.refresh(blog_obj)
    return blog_obj             