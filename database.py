import sqlite3
from datetime import datetime

DB_NAME = "jobs.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            url TEXT UNIQUE,
            posted_date TEXT,
            location TEXT
        )
    """)

    conn.commit()
    conn.close()


# Save jobs only if new (unique URL)
def save_if_new(jobs):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    new_jobs = []

    for job in jobs:
        try:
            c.execute("""
                INSERT INTO jobs (title, url, posted_date, location)
                VALUES (?, ?, ?, ?)
            """, (
                job["title"],
                job["url"],
                job.get("posted_date"),
                job.get("location")
            ))
            conn.commit()
            new_jobs.append(job)
        except sqlite3.IntegrityError:
            pass  # duplicate job

    conn.close()
    return new_jobs


def clear_all_rows():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM jobs")
    conn.commit()
    conn.close()
