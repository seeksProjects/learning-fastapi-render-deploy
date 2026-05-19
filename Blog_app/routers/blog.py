from fastapi import APIRouter

router = APIRouter(prefix="/blog", tags=["Blogs"])


# Froms

from fastapi import FastAPI, Depends, status, Response, HTTPException
from typing import List

from .. import schemas
from .. import models
from ..repositories import blog
from ..database import engine, SessionLocal, get_db
from sqlalchemy.orm import Session
from ..oauth2 import get_current_user

#


# RETRIEVING DATA FROM OUR DATABASE
@router.get("/", response_model=List[schemas.ShowBlog])
def retreive_all(
    db: Session = Depends(get_db),
    get_current_user: schemas.UserBase = Depends(get_current_user),
):
    return blog.retreive_all(db)
    # def retreive is func. we defined the parameters
    # blog.retreive is from repositories/blog.py
    # we pass the argument (what the parameter above requires in our func)


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_blog(request: schemas.Blog, db: Session = Depends(get_db)):
    return blog.create_blog(request, db)


@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.ShowBlog)
def retrieve_blog(id, response: Response, db: Session = Depends(get_db)):
    return blog.retrieve_blog(id, response, db)


@router.delete("/{id}")
def remove_blog(id: int, db: Session = Depends(get_db)):
    return blog.remove_blog(id, db)


@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED)
def change(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
    return blog.change(id, request, db)
