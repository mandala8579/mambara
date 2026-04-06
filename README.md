# mambara

A minimal Flask-based captive portal demo.

## What it does

- Redirects common device captive-check URLs to `/portal`.
- Serves a guest sign-in page.
- Logs basic session information (`email`, `access_code`, IP, user-agent, timestamp) to `data/sessions.csv`.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open `http://localhost:8080/portal`.

## Notes

This is an application-layer captive portal prototype. To make it a true network captive portal, pair it with AP/DNS/firewall/NAT rules that force unauthenticated clients to this service.
