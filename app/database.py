"""In-memory bot database for beacon-lab-144."""

# Initial bot fleet data
bots = [
    {
        "id": "bot-001",
        "name": "orca-primary",
        "status": "online",
        "subscription_tier": "pro",
    },
    {
        "id": "bot-002",
        "name": "orca-secondary",
        "status": "idle",
        "subscription_tier": "basic",
    },
]

def list_bots():
    """Return all bots."""
    return list(bots)

def get_bot(bot_id: str):
    """Get a single bot by ID, or None."""
    for b in bots:
        if b["id"] == bot_id:
            return b
    return None

def create_bot(name: str, subscription_tier: str):
    """Create a new bot and return it."""
    import uuid
    bot_id = f"bot-{uuid.uuid4().hex[:4]}"
    new_bot = {
        "id": bot_id,
        "name": name,
        "status": "online",
        "subscription_tier": subscription_tier,
    }
    bots.append(new_bot)
    return new_bot

def update_bot_status(bot_id: str, status: str):
    """Update a bot status."""
    for b in bots:
        if b["id"] == bot_id:
            b["status"] = status
            return b
    return None
