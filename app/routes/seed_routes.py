from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database import get_db
from app.models.user import User
from app.models.board_config import BoardConfig
from app.models.game_participant import GameParticipant
from app.models.move import Move
from app.models.leaderboard_entry import LeaderboardEntry
from app.utils.auth import get_password_hash

seed_router = APIRouter()

@seed_router.post("/seed")
def seed_database(db: Session = Depends(get_db)):
    """Populate the database with demo data for all tables.
    The endpoint is idempotent - repeated calls will not create duplicate rows.
    """
    # ---------- Users ----------
    if not db.query(User).first():
        demo_users = [
            {"email": "alex.chen@example.com", "username": "alexchen", "password": "Pass1234", "avatar_url": None},
            {"email": "maria.garcia@example.com", "username": "mariagarcia", "password": "Secure5678", "avatar_url": None},
            {"email": "james.kim@example.com", "username": "jameskim", "password": "KimPass9012", "avatar_url": None},
            {"email": "lina.park@example.com", "username": "linapark", "password": "Park2023!", "avatar_url": None},
            {"email": "omar.nasir@example.com", "username": "omarnasir", "password": "Nasir$456", "avatar_url": None},
        ]
        for u in demo_users:
            try:
                user = User(
                    email=u["email"],
                    username=u["username"],
                    password_hash=get_password_hash(u["password"]),
                    avatar_url=u["avatar_url"],
                )
                db.add(user)
                db.flush()  # obtain id for FK use later
            except IntegrityError:
                db.rollback()
        db.commit()

    # ---------- Board Config ----------
    if not db.query(BoardConfig).first():
        try:
            board_cfg = BoardConfig(
                config_json="""{"snakes":[{"start":16,"end":6}],"ladders":[{"start":3,"end":22}]}"""
            )
            db.add(board_cfg)
            db.commit()
        except IntegrityError:
            db.rollback()

    # ---------- Game Participants ----------
    if not db.query(GameParticipant).first():
        # Assume a dummy game_session_id = 1 for all participants
        participants = []
        for user in db.query(User).limit(5).all():
            participants.append(
                GameParticipant(
                    game_session_id=1,
                    user_id=user.id,
                    role="player",
                    status="joined",
                )
            )
        try:
            db.bulk_save_objects(participants)
            db.commit()
        except IntegrityError:
            db.rollback()

    # ---------- Moves ----------
    if not db.query(Move).first():
        moves = []
        # Create 10 demo moves across the dummy game session
        for i in range(1, 11):
            moves.append(
                Move(
                    game_session_id=1,
                    player_id=db.query(User).offset(i % 5).first().id,
                    dice_value=(i % 6) + 1,
                )
            )
        try:
            db.bulk_save_objects(moves)
            db.commit()
        except IntegrityError:
            db.rollback()

    # ---------- Leaderboard Entries ----------
    if not db.query(LeaderboardEntry).first():
        entries = []
        for user in db.query(User).limit(5).all():
            entries.append(
                LeaderboardEntry(
                    user_id=user.id,
                    win_rate=0.5,
                    total_wins=5,
                    total_losses=5,
                )
            )
        try:
            db.bulk_save_objects(entries)
            db.commit()
        except IntegrityError:
            db.rollback()

    return {"status": "seeded"}
