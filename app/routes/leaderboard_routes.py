from fastapi import APIRouter, Depends, HTTPException, Query, Path
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from typing import Optional, List

from app.database import get_db
from app.models.leaderboard_entry import LeaderboardEntry
from app.models.user import User
from app.utils.auth import get_current_user
from app.schemas.leaderboard import LeaderboardCreate, LeaderboardUpdate, LeaderboardRead

# ---------------------------------------------------------------------------
# OAuth2 scheme - token endpoint defined elsewhere (auth routes)
# ---------------------------------------------------------------------------
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

leaderboard_router = APIRouter()

# ---------------------------------------------------------------------------
# Helper to compute win_rate if not supplied
# ---------------------------------------------------------------------------
def _compute_win_rate(wins: int, losses: int) -> float:
    total = wins + losses
    return (wins / total) if total > 0 else 0.0

# ---------------------------------------------------------------------------
# GET /leaderboard - paginated list, optional username search
# ---------------------------------------------------------------------------
@leaderboard_router.get("/leaderboard", response_model=dict)
def list_leaderboard(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    search: Optional[str] = Query(None, min_length=1),
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme),
):
    query = db.query(LeaderboardEntry).join(User, LeaderboardEntry.user_id == User.id)
    if search:
        query = query.filter(User.username.ilike(f"%{search}%"))
    total = query.count()
    entries = (
        query.order_by(LeaderboardEntry.win_rate.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
    items: List[LeaderboardRead] = []
    for entry in entries:
        username = db.query(User.username).filter(User.id == entry.user_id).scalar()
        items.append(
            LeaderboardRead(
                user_id=entry.user_id,
                username=username,
                wins=entry.wins,
                losses=entry.losses,
                win_rate=entry.win_rate,
            )
        )
    return {"items": [item.model_dump() for item in items], "total": total}

# ---------------------------------------------------------------------------
# GET /leaderboard/{user_id}
# ---------------------------------------------------------------------------
@leaderboard_router.get("/leaderboard/{user_id}", response_model=LeaderboardRead)
def get_leaderboard_entry(
    user_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme),
):
    entry = (
        db.query(LeaderboardEntry)
        .filter(LeaderboardEntry.user_id == user_id)
        .first()
    )
    if not entry:
        raise HTTPException(status_code=404, detail="Not found")
    username = db.query(User.username).filter(User.id == user_id).scalar()
    return LeaderboardRead(
        user_id=entry.user_id,
        username=username,
        wins=entry.wins,
        losses=entry.losses,
        win_rate=entry.win_rate,
    )

# ---------------------------------------------------------------------------
# POST /leaderboard - create or refresh entry (admin operation)
# ---------------------------------------------------------------------------
@leaderboard_router.post("/leaderboard", response_model=LeaderboardRead, status_code=201)
def create_or_refresh_leaderboard(
    payload: LeaderboardCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    entry = (
        db.query(LeaderboardEntry)
        .filter(LeaderboardEntry.user_id == payload.user_id)
        .first()
    )
    win_rate = (
        payload.win_rate
        if payload.win_rate is not None
        else _compute_win_rate(payload.wins, payload.losses)
    )
    if entry:
        entry.wins = payload.wins
        entry.losses = payload.losses
        entry.win_rate = win_rate
    else:
        entry = LeaderboardEntry(
            user_id=payload.user_id,
            wins=payload.wins,
            losses=payload.losses,
            win_rate=win_rate,
        )
        db.add(entry)
    db.commit()
    db.refresh(entry)
    username = db.query(User.username).filter(User.id == entry.user_id).scalar()
    return LeaderboardRead(
        user_id=entry.user_id,
        username=username,
        wins=entry.wins,
        losses=entry.losses,
        win_rate=entry.win_rate,
    )

# ---------------------------------------------------------------------------
# PUT /leaderboard/{user_id}
# ---------------------------------------------------------------------------
@leaderboard_router.put("/leaderboard/{user_id}", response_model=LeaderboardRead)
def update_leaderboard_entry(
    payload: LeaderboardUpdate,
    user_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    entry = (
        db.query(LeaderboardEntry)
        .filter(LeaderboardEntry.user_id == user_id)
        .first()
    )
    if not entry:
        raise HTTPException(status_code=404, detail="Not found")
    if payload.wins is not None:
        entry.wins = payload.wins
    if payload.losses is not None:
        entry.losses = payload.losses
    if payload.win_rate is not None:
        entry.win_rate = payload.win_rate
    else:
        entry.win_rate = _compute_win_rate(entry.wins, entry.losses)
    db.commit()
    db.refresh(entry)
    username = db.query(User.username).filter(User.id == entry.user_id).scalar()
    return LeaderboardRead(
        user_id=entry.user_id,
        username=username,
        wins=entry.wins,
        losses=entry.losses,
        win_rate=entry.win_rate,
    )

# ---------------------------------------------------------------------------
# DELETE /leaderboard/{user_id}
# ---------------------------------------------------------------------------
@leaderboard_router.delete("/leaderboard/{user_id}", status_code=204)
def delete_leaderboard_entry(
    user_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    entry = (
        db.query(LeaderboardEntry)
        .filter(LeaderboardEntry.user_id == user_id)
        .first()
    )
    if not entry:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(entry)
    db.commit()
    return None
