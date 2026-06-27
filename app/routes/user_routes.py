from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

from app.database import get_db
from app.models.user import User
from app.utils.auth import get_current_user, get_password_hash
from app.schemas.user import UserUpdate  # Imported to avoid duplicate definition
from app.schemas.auth import RegisterRequest

user_router = APIRouter()

class UserRead(BaseModel):
    id: int
    email: EmailStr
    username: str
    avatar_url: Optional[str] = None
    is_active: Optional[bool] = None

    model_config = {"from_attributes": True}

@user_router.post("/users", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(
    user_in: RegisterRequest,
    db: Session = Depends(get_db),
):
    existing = (
        db.query(User)
        .filter(or_(User.email == user_in.email, User.username == user_in.username))
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="Email or username already registered")
    hashed = get_password_hash(user_in.password)
    user = User(
        email=user_in.email,
        username=user_in.username,
        password_hash=hashed,
        avatar_url=user_in.avatar_url,
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@user_router.get("/users", response_model=dict)
def list_users(
    username: Optional[str] = Query(None, min_length=1),
    is_active: Optional[bool] = Query(None),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    query = db.query(User)
    if username:
        query = query.filter(User.username.ilike(f"%{username}%"))
    if is_active is not None:
        query = query.filter(User.is_active == is_active)
    total = query.count()
    users = query.offset(offset).limit(limit).all()
    return {"items": users, "total": total}

@user_router.get("/users/{user_id}", response_model=UserRead)
def get_user(
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    return user

@user_router.put("/users/{user_id}", response_model=UserRead)
def update_user(
    user_update: UserUpdate,
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    if user_update.username is not None:
        user.username = user_update.username
    if user_update.avatar_url is not None:
        user.avatar_url = user_update.avatar_url
    db.commit()
    db.refresh(user)
    return user

@user_router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(user)
    db.commit()
    return
