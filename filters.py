import re
from datetime import datetime

# Jobs allowed
KEYWORDS = [
    "software engineer",
    "software developer",
    "member of technical staff",
    "full stack developer",
    "backend engineer",
    "backend developer",
    "full stack engineer",
    "ai software developer",
    "ai software engineer"
]

def is_us_location(location: str):
    if not location:
        return False

    us_terms = ["united states", "usa", "us", "remote - united states"]
    loc = location.lower()

    return any(term in loc for term in us_terms)


def title_matches(title: str):
    title_lower = title.lower()
    return any(k in title_lower for k in KEYWORDS)


def is_posted_today(posted_date: str):
    if not posted_date:
        return False
    today = datetime.now().strftime("%Y-%m-%d")
    return posted_date == today
