from fastapi import APIRouter

router = APIRouter(prefix="/blog", tags=["Blogs"])


# Froms

from fastapi import FastAPI, Depends, status, Response, HTTPException
from typing import List

from .. import schemas
from .. import models
from ..database import engine, SessionLocal, get_db
from sqlalchemy.orm import Session

#


# RETRIEVING DATA FROM OUR DATABASE


def retreive_all(db: Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs


def create_blog(request: schemas.Blog, db: Session = Depends(get_db)):
    # Inside your main.py endpoint
    new_blog = models.Blog(
        title=request.title,
        body=request.body,
        user_id=1,  # Or pass a dynamic logged-in user id here later!
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


def retrieve_blog(id, response: Response, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"blog with id {id} is not available",
        )
        # response.status_code = status.HTTP_404_NOT_FOUND
        # response_model is a parameter defines our response as pydantic schema
    return blog


def remove_blog(id: int, db: Session = Depends(get_db)):
    # 1. target the specific record using filter, then call delete()
    deleted_count = (
        db.query(models.Blog)
        .filter(models.Blog.id == id)
        .delete(synchronize_session="evaluate")
    )

    # 2. If no rows were deleted, the blog didn't exist
    if not deleted_count:
        raise HTTPException(status_code=404, detail="Blog not found")

    # 3. Commit the deletion to save changes to your SQLite file
    db.commit()

    return {"detail": "Blog successfully deleted"}


def change(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
    # 1. Target the query
    blog_query = db.query(models.Blog).filter(models.Blog.id == id)

    # 2. Check if the blog post even exists first
    if not blog_query.first():
        raise HTTPException(status_code=404, detail=f"Blog with id {id} not found")

    # 3. Convert Pydantic model into a dictionary and update
    blog_query.update(**request.model_dump())

    db.commit()
    return "done"
