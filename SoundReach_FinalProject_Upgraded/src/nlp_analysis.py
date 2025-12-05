
import random

BRAND_VOICE = "warm, appreciative, authentic"

TEMPLATES = [
    "Thank you so much for the love, it really means a lot 💙",
    "I appreciate you more than you know, thanks for listening! 🙌",
    "So glad this connected with you, thank you for the support 🎵",
    "Your support keeps me going, truly appreciate you! ✨",
]

def generate_reply(post_text: str) -> str:
    """Return a short, on-brand reply suggestion."""
    base = random.choice(TEMPLATES)
    return base
