from __future__ import annotations

import csv
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

DATA_DIR = Path("data")
SESSIONS_FILE = DATA_DIR / "sessions.csv"

CAPTIVE_PATHS = {
    "/generate_204",  # Android
    "/gen_204",  # Android (alternate)
    "/hotspot-detect.html",  # Apple
    "/library/test/success.html",  # Apple
    "/ncsi.txt",  # Windows
    "/connecttest.txt",  # Windows
    "/fwlink",  # Windows fallback
    "/success.txt",  # Various devices
}


def ensure_storage() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not SESSIONS_FILE.exists():
        with SESSIONS_FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp_utc", "ip", "email", "access_code", "user_agent"])


@app.before_request
def force_portal():
    if request.path in CAPTIVE_PATHS:
        return redirect(url_for("portal"), code=302)
    return None


@app.get("/")
def root():
    return redirect(url_for("portal"), code=302)


@app.get("/portal")
def portal():
    return render_template("portal.html")


@app.post("/portal")
def portal_submit():
    ensure_storage()
    email = request.form.get("email", "").strip()
    access_code = request.form.get("access_code", "").strip()
    user_agent = request.headers.get("User-Agent", "")
    ip_address = request.headers.get("X-Forwarded-For", request.remote_addr or "")

    with SESSIONS_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                datetime.now(timezone.utc).isoformat(),
                ip_address,
                email,
                access_code,
                user_agent,
            ]
        )

    return render_template("success.html")


if __name__ == "__main__":
    ensure_storage()
    app.run(host="0.0.0.0", port=8080, debug=False)
