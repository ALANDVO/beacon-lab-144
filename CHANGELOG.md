# Changelog

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development.

### Fixed
- **PATCH /api/bots/{bot_id}/status** now requires `?status=` query parameter; previously `status: str = None` default silently set bot status to `None`

### Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 0.1.0 — 2026-12-14

### Added
- Bot Fleet API (bot-fleet-api feature)
  - GET /api/bots — List all bots
  - POST /api/bots — Create a new bot
  - GET /api/bots/{bot_id} — Get a specific bot
- In-memory bot database (app/database.py)
- FastAPI backend (app/main.py)
- pytest test suite (tests/test_bots.py) with 5 tests
- README with contact information
- PLAN.md and feature-plan.json

### Fixed
- Initial route registration issues with FastAPI include_router
- POST /api/bots parameter handling via Pydantic model

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
