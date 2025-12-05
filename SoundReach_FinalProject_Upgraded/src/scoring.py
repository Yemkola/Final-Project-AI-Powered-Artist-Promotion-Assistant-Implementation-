
from datetime import datetime
import math

def normalize_engagement(likes, comments):
    total = likes + comments
    return total / (total + 50) if total > 0 else 0

def sentiment_score(text):
    positive = ["great", "love", "amazing", "fire", "nice", "beautiful", "inspiring", "vibe"]
    negative = ["bad", "terrible", "mid", "hate", "boring", "ugly"]

    score = 0
    txt = text.lower()

    for p in positive:
        if p in txt:
            score += 1
    for n in negative:
        if n in txt:
            score -= 1

    # clamp between -2 and 2 for safety, then scale to 0–1
    score = max(-2, min(2, score))
    return (score + 2) / 4.0

def recency_factor(ts):
    if not isinstance(ts, datetime):
        return 0.5
    now = datetime.now()
    hours = (now - ts).total_seconds() / 3600
    # 0 hours -> 1.0, 72+ hours -> 0
    return max(0.0, 1.0 - hours / 72.0)

def score_post(row):
    likes = row.get("likes", 0)
    comments = row.get("comments", 0)
    eng = normalize_engagement(likes, comments)
    sent = sentiment_score(row.get("text", ""))
    rec = recency_factor(row.get("timestamp", None))

    return round(0.45 * eng + 0.35 * sent + 0.20 * rec, 4)
