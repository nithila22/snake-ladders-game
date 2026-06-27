from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.utils.auth import verify_password, get_password_hash, create_access_token
from app.schemas.auth import LoginRequest, RegisterRequest, Token

auth_router = APIRouter()

# Helper to lazily import the User model to avoid duplicate table registration
def _get_user_model():
    from app.models.user import User  # Imported inside function per spec
    return User

# Register endpoint (public)
@auth_router.post("/auth/register", response_model=Token, status_code=status.HTTP_201_CREATED)
def register_user(
    reg: RegisterRequest,
    db: Session = Depends(get_db),
):
    User = _get_user_model()
    # Check for existing email
    existing = db.query(User).filter(User.email == reg.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    # Create new user
    hashed_pw = get_password_hash(reg.password)
    user = User(
        email=reg.email,
        username=reg.username,
        password=hashed_pw,
        avatar_url=reg.avatar_url,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    # Issue JWT for the new user
    access_token = create_access_token(data={"sub": str(user.id)})
    return Token(access_token=access_token)

# Login endpoint (public)
@auth_router.post("/auth/login", response_model=Token)
def login_user(
    login: LoginRequest,
    db: Session = Depends(get_db),
):
    User = _get_user_model()
    user = db.query(User).filter(User.email == login.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email or password",
        )
    if not verify_password(
        login.password,
        getattr(user, "password", getattr(user, "password_hash", "")),
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email or password",
        )
    access_token = create_access_token(data={"sub": str(user.id)})
    return Token(access_token=access_token)
