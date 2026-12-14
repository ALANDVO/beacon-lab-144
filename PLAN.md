# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

bot-fleet-api

## Roadmap

### bot-fleet-api — Bot Fleet API

Status: done

Acceptance:
- GET /api/bots returns list of bots
- POST /api/bots creates a new bot
- GET /api/bots/{bot_id} returns single bot

Implementation: `app/main.py FastAPI app with direct route definitions`, `app/database.py in-memory bot storage`, `tests/test_bots.py pytest tests`

Tests: `tests/test_bots.py`

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
