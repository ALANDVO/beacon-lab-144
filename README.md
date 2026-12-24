# beacon-lab-144 — Alan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


**Orca lets you run a fleet of bots with your own subscription**  
(e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.

## Contact
- **Website:** https://alanvo.net
- **X:** https://x.com/alanvoasi

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server
uvicorn app.main:app --reload

# Visit http://localhost:8000/docs for API documentation
```

## API Endpoints

- `GET /api/bots` — List all bots in your fleet
- `POST /api/bots` — Create a new bot (provide `name` and `subscription_tier` in JSON body)
- `GET /api/bots/{bot_id}` — Get a specific bot by ID
- `GET /health` — Health check endpoint

Maintainer: Alan Vo <alanvo@gmail.com>
