"""FastAPI application entry point for beacon-lab-144."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


app = FastAPI(
    title="beacon-lab-144 Bot Fleet API",
    description="Orca lets you run a fleet of bots with your own subscription",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class BotCreate(BaseModel):
    name: str
    subscription_tier: str


# Bot fleet routes - defined directly on the app


@app.get("/api/bots", response_model=list)
def list_bots():
    """Return all bots."""
    from app.database import list_bots
    return list_bots()


@app.post("/api/bots", response_model=dict)
def create_bot(bot: BotCreate):
    """Create a new bot."""
    from app.database import create_bot
    created = create_bot(bot.name, bot.subscription_tier)
    return created


@app.get("/api/bots/{bot_id}", response_model=dict)
def get_bot(bot_id: str):
    """Get a single bot by ID."""
    from app.database import get_bot
    bot = get_bot(bot_id)
    if not bot:
        raise HTTPException(status_code=404, detail="Bot not found")
    return bot


@app.get("/health", include_in_schema=False)
def health():
    """Health check."""
    return {"status": "ok"}


@app.patch("/api/bots/{bot_id}/status", response_model=dict)
def update_bot_status_endpoint(bot_id: str, status: str = None):
    """Update a bot's status via query parameter."""
    from app.database import update_bot_status
    updated = update_bot_status(bot_id, status)
    if not updated:
        raise HTTPException(status_code=404, detail="Bot not found")
    return updated
