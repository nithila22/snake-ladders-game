from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from typing import Optional, List

from pydantic import BaseModel, Field

from app.database import get_db
# Import the SQLAlchemy model with an alias to avoid name clash with the Pydantic schema
from app.models.game import Game as GameModel  # noqa: F401
# Import Pydantic schemas for request validation and response models
from app.schemas.game import GameCreate, GameUpdate, GameRead as GameSchema
from app.utils.auth import get_current_user, oauth2_scheme

# Router variable must be named exactly "game_router"
game_router = APIRouter()

# ---------------------------------------------------------------------------
# List games with optional filters and pagination
# ---------------------------------------------------------------------------
@game_router.get("/games", response_model=dict)
def list_games(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    title: Optional[str] = Query(None),
    invite_code: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(GameModel)
    if title:
        query = query.filter(GameModel.title.ilike(f"%{title}%"))
    if invite_code:
        query = query.filter(GameModel.invite_code == invite_code)
    if status:
        query = query.filter(GameModel.status == status)

    total = query.count()
    games: List[GameModel] = query.offset(offset).limit(limit).all()
    return {"items": games, "total": total}

# ---------------------------------------------------------------------------
# Retrieve a single game by ID
# ---------------------------------------------------------------------------
@game_router.get("/games/{game_id}", response_model=GameSchema)
def get_game(
    game_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
):
    game = db.query(GameModel).filter(GameModel.id == game_id).first()
    if not game:
        raise HTTPException(status_code=404, detail="Not found")
    return game

# ---------------------------------------------------------------------------
# Create a new game session (authenticated)
# ---------------------------------------------------------------------------
@game_router.post("/games", response_model=GameSchema, status_code=status.HTTP_201_CREATED)
def create_game(
    game_in: GameCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    # Assuming the Game model has a column to store the creator (e.g., owner_id)
    game_data = game_in.dict()
    if hasattr(GameModel, "owner_id"):
        game_data["owner_id"] = current_user.id  # type: ignore[attr-defined]
    game = GameModel(**game_data)
    db.add(game)
    db.commit()
    db.refresh(game)
    return game

# ---------------------------------------------------------------------------
# Update an existing game session (authenticated)
# ---------------------------------------------------------------------------
@game_router.put("/games/{game_id}", response_model=GameSchema)
def update_game(
    game_in: GameUpdate,
    game_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    game = db.query(GameModel).filter(GameModel.id == game_id).first()
    if not game:
        raise HTTPException(status_code=404, detail="Not found")
    update_data = game_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(game, field, value)
    db.commit()
    db.refresh(game)
    return game

# ---------------------------------------------------------------------------
# Delete (cancel) a game session before it starts (authenticated)
# ---------------------------------------------------------------------------
@game_router.delete("/games/{game_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_game(
    game_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    game = db.query(GameModel).filter(GameModel.id == game_id).first()
    if not game:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(game)
    db.commit()
    return None
