from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.move import Move
from app.models.game_participant import GameParticipant
from app.models.leaderboard_entry import LeaderboardEntry

stats_router = APIRouter()

@stats_router.get("/stats/summary")
def get_stats_summary(db: Session = Depends(get_db)):
    """Return aggregate counts for the dashboard.

    The response includes four numeric metrics:
    - total_users
    - total_moves
    - total_participants
    - total_leaderboard_entries
    """
    total_users = db.query(User).count()
    total_moves = db.query(Move).count()
    total_participants = db.query(GameParticipant).count()
    total_leaderboard_entries = db.query(LeaderboardEntry).count()
    return {
        "total_users": total_users,
        "total_moves": total_moves,
        "total_participants": total_participants,
        "total_leaderboard_entries": total_leaderboard_entries,
    }
