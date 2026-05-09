from fastapi import FastAPI
from .routers import blog, user, authentication
from . import models
from .databse import engine

app = FastAPI(title="Blog API", description="A simple blog API with user authentication")

models.base.metadata.create_all(engine)

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Blog API"}