from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional, List

from app.database import get_db
from app.models.game_participant import GameParticipant
from app.models.user import User
from app.utils.auth import get_current_user, oauth2_scheme
from app.schemas.participant import ParticipantCreate, ParticipantUpdate, ParticipantResponse

participant_router = APIRouter()

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------
def _get_participant(db: Session, participant_id: int) -> GameParticipant:
    participant = (
        db.query(GameParticipant)
        .filter(GameParticipant.id == participant_id)
        .first()
    )
    if not participant:
        raise HTTPException(status_code=404, detail="Participant not found")
    return participant

# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------
@participant_router.get("/participants", response_model=dict)
def list_participants(
    username: Optional[str] = Query(default=None, min_length=1),
    game_id: Optional[int] = Query(default=None, ge=1),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """Search participants by username and/or game_id with pagination.
    Returns a dict with `items` and `total` keys.
    """
    query = db.query(GameParticipant).join(User, GameParticipant.user_id == User.id)

    if username:
        query = query.filter(User.username.ilike(f"%{username}%"))
    if game_id:
        query = query.filter(GameParticipant.game_session_id == game_id)

    total = query.with_entities(func.count()).scalar()
    participants = query.offset(offset).limit(limit).all()

    items: List[ParticipantResponse] = [ParticipantResponse.from_orm(p) for p in participants]
    return {"items": items, "total": total}

@participant_router.get("/participants/{participant_id}", response_model=ParticipantResponse)
def get_participant(
    participant_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    participant = _get_participant(db, participant_id)
    return ParticipantResponse.from_orm(participant)

@participant_router.post("/participants", response_model=ParticipantResponse, status_code=201)
def create_participant(
    participant_in: ParticipantCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    # Verify invite code if provided (placeholder logic - real validation would check a separate table)
    if participant_in.invite_code:
        if len(participant_in.invite_code) != 8:
            raise HTTPException(status_code=400, detail="Invalid invite code length")
    new_participant = GameParticipant(
        game_session_id=participant_in.game_session_id,
        user_id=current_user.id,
        role=participant_in.role,
        order=participant_in.order,
    )
    db.add(new_participant)
    db.commit()
    db.refresh(new_participant)
    return ParticipantResponse.from_orm(new_participant)

@participant_router.put("/participants/{participant_id}", response_model=ParticipantResponse)
def update_participant(
    participant_in: ParticipantUpdate,
    participant_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    participant = _get_participant(db, participant_id)
    if participant.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Operation not permitted")
    if participant_in.role is not None:
        participant.role = participant_in.role
    if participant_in.order is not None:
        participant.order = participant_in.order
    db.commit()
    db.refresh(participant)
    return ParticipantResponse.from_orm(participant)

@participant_router.delete("/participants/{participant_id}", status_code=204)
def delete_participant(
    participant_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    participant = _get_participant(db, participant_id)
    if participant.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Operation not permitted")
    db.delete(participant)
    db.commit()
    return None
