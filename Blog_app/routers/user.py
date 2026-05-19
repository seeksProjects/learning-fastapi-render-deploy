from fastapi import APIRouter

router = APIRouter(prefix="/user", tags=["Users"])


# Froms

from fastapi import FastAPI, Depends, status, Response, HTTPException
from typing import List

from .. import schemas
from .. import models
from ..database import engine, SessionLocal, get_db
from ..repositories import user
from ..hashing import Hash
from sqlalchemy.orm import Session

#


# models.Base.metadata.create_all(engine)


# --- 1. CREATE USER ---
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.ShowUser)
def create_user(request: schemas.UserCreate, db: Session = Depends(get_db)):
    return user.create_user(request, db)


# --- 2. GET ALL USERS ---
@router.get(
    "/", response_model=List[schemas.ShowUser]
)  # 💡 Changed response_model to ShowUser
def retreive_all_user(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return user.retreive_all_user(db)


# --- 3. GET SINGLE USER ---
@router.get(
    "/{id}",
    status_code=status.HTTP_200_OK,
    response_model=schemas.ShowUser,
)  # 💡 Changed to ShowUser
def retrieve_user(id: int, db: Session = Depends(get_db)):  # Added id type validation
    return user.retrieve_user(id, db)


# --- 4. UPDATE USER ---
@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED)
def update_user(id: int, request: schemas.UserCreate, db: Session = Depends(get_db)):
    return user.update_user(id, request, db)
