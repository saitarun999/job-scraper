import json
import asyncio
from scraper import scrape_job_page
from database import init_db, save_if_new
from email_sender import send_email
from extract_links import extract_links

urls = extract_links("document/TargetCompanies.docx")

async def main():
    init_db()

    print(f"Loaded {len(urls)} job site URLs")
    all_new_jobs = []

    for url in urls:
        print(f"Scraping {url}…")
        jobs = await scrape_job_page(url)

        if jobs:
            new = save_if_new(jobs)
            all_new_jobs.extend(new)
            print(f" → Saved {len(new)} new filtered jobs")

    if all_new_jobs:
        send_email(all_new_jobs)
        print("EMAIL SENT!")
    else:
        print("NO NEW JOBS TODAY")

asyncio.run(main())
