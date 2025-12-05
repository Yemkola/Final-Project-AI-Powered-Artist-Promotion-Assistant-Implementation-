
import csv
from datetime import datetime
from pathlib import Path

def ensure_reply_log(path: str):
    p = Path(path)
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["platform", "user", "post_text", "approved_reply", "timestamp"])

def log_reply(path: str, platform: str, user: str, post_text: str, reply: str):
    ensure_reply_log(path)
    with open(path, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([platform, user, post_text, reply, datetime.now().isoformat()])
