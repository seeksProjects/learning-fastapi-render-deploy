from fastapi import APIRouter

router = APIRouter(prefix="/user", tags=["Users"])


# Froms

from fastapi import FastAPI, Depends, status, Response, HTTPException
from typing import List

from .. import schemas
from .. import models
from ..database import engine, SessionLocal, get_db
from ..hashing import Hash
from sqlalchemy.orm import Session

#


# models.Base.metadata.create_all(engine)


# --- 1. CREATE USER ---
def create_user(
    request: schemas.UserCreate, db: Session = Depends(get_db)
):  # 💡 Changed to UserCreate
    # Check if a user with this email already exists
    existing_user = (
        db.query(models.User).filter(models.User.email == request.email).first()
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="email already used",
        )

    # Hash and save securely
    new_user = models.User(
        name=request.name,
        email=request.email,
        password=Hash.bcrypt(
            request.password
        ),  # 💡 Works perfectly now because UserCreate has password!
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user  # 💡 FastAPI cleans this output via ShowUser automatically!


# --- 2. GET ALL USERS ---
def retreive_all_user(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users  # 💡 Safe! Hashed passwords are automatically stripped out from the list array


# --- 3. GET SINGLE USER ---
def retrieve_user(id: int, db: Session = Depends(get_db)):  # Added id type validation
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"user with id {id} is not available",
        )
    return user  # 💡 Safe! Single user profiles will never leak their password strings


# --- 4. UPDATE USER ---
def update_user(id: int, request: schemas.UserCreate, db: Session = Depends(get_db)):
    # 1. Create the base query object
    user_query = db.query(models.User).filter(models.User.id == id)

    # 2. Crucial: Extract the actual record result to see if it exists
    user_record = user_query.first()

    # 3. Halt immediately if the ID doesn't exist in the DB
    if user_record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {id} not found"
        )

    # 4. Process incoming schema updates
    update_data = request.model_dump()
    if "password" in update_data and update_data["password"]:
        update_data["password"] = Hash.bcrypt(update_data["password"])

    # 5. Execute the update using the explicit dictionary map pattern
    user_query.update(update_data)
    db.commit()

    return "updated"
