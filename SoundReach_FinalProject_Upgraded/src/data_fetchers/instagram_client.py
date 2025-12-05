
import json
import pandas as pd
from datetime import datetime

def load_instagram_posts():
    try:
        with open("data/posts_instagram.json") as f:
            data = json.load(f)
    except FileNotFoundError:
        return pd.DataFrame(columns=["platform", "user", "text", "likes", "comments", "timestamp", "sentiment"])

    for d in data:
        d["timestamp"] = datetime.fromisoformat(d["timestamp"])
        d["sentiment"] = 0.0  # placeholder; scoring module will compute more detailed sentiment if needed

    return pd.DataFrame(data)
