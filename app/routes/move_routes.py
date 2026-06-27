from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.move import Move
from app.schemas.move import MoveCreate, MoveUpdate, MoveRead

move_router = APIRouter()

# ---------- Endpoints ----------

@move_router.get("/moves", response_model=dict)
def list_moves(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    total = db.query(func.count(Move.id)).scalar() or 0
    moves = (
        db.query(Move)
        .order_by(Move.id)
        .offset(offset)
        .limit(limit)
        .all()
    )
    return {"items": [MoveRead.from_orm(m) for m in moves], "total": total}

@move_router.get("/moves/{move_id}", response_model=MoveRead)
def get_move(
    move_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
):
    move = db.query(Move).filter(Move.id == move_id).first()
    if not move:
        raise HTTPException(status_code=404, detail="Not found")
    return MoveRead.from_orm(move)

@move_router.post("/moves", response_model=MoveRead, status_code=status.HTTP_201_CREATED)
def create_move(
    move_in: MoveCreate,
    db: Session = Depends(get_db),
):
    move = Move(**move_in.dict())
    db.add(move)
    db.commit()
    db.refresh(move)
    return MoveRead.from_orm(move)

@move_router.put("/moves/{move_id}", response_model=MoveRead)
def update_move(
    move_in: MoveUpdate,
    move_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
):
    move = db.query(Move).filter(Move.id == move_id).first()
    if not move:
        raise HTTPException(status_code=404, detail="Not found")
    update_data = move_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(move, field, value)
    db.commit()
    db.refresh(move)
    return MoveRead.from_orm(move)

@move_router.delete("/moves/{move_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_move(
    move_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
):
    move = db.query(Move).filter(Move.id == move_id).first()
    if not move:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(move)
    db.commit()
    return None
