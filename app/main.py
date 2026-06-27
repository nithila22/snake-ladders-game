from fastapi import FastAPI

from app.database import engine, Base

# Import all models so that relationships are registered
from app.models.user import *  # noqa: F401
from app.models.move import *  # noqa: F401
from app.models.leaderboard_entry import *  # noqa: F401
from app.models.board_config import *  # noqa: F401
from app.models.game_participant import *  # noqa: F401
from app.models.game_session import *  # noqa: F401

# Create tables
Base.metadata.create_all(bind=engine)

# Import routers
from app.routes.stats_routes import stats_router
from app.routes.auth_routes import auth_router
from app.routes.seed_routes import seed_router
from app.routes.game_routes import game_router
from app.routes.user_routes import user_router
from app.routes.participant_routes import participant_router
from app.routes.move_routes import move_router
from app.routes.leaderboard_routes import leaderboard_router

app = FastAPI()

# CORS (required for frontend access)
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health endpoint (required for deployment health checks)
@app.get("/health")
def health():
    return {"status": "ok"}

# Register routers
app.include_router(stats_router)
app.include_router(auth_router)
app.include_router(seed_router)
app.include_router(game_router)
app.include_router(user_router)
app.include_router(participant_router)
app.include_router(move_router)
app.include_router(leaderboard_router)
