import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import requests
from datetime import datetime
from filters import title_matches, is_us_location, is_posted_today

def extract_jobs_from_html(html, base_url):
    soup = BeautifulSoup(html, "lxml")
    jobs = []

    # ALL job boards share similar structures (title + link)
    for a in soup.find_all("a"):
        title = a.get_text(strip=True)
        url = a.get("href")

        if not url or not title:
            continue

        # Fix relative URLs
        if url.startswith("/"):
            url = base_url.rstrip("/") + url

        # temporary job object
        job = {
            "title": title,
            "url": url,
            "posted_date": datetime.now().strftime("%Y-%m-%d"),  # assume today
            "location": title  # fallback — scraper must improve later
        }

        # APPLY FILTERS
        if not title_matches(job["title"]):
            continue
        if not is_us_location(job["location"]):
            continue
        if not is_posted_today(job["posted_date"]):
            continue

        jobs.append(job)

    return jobs


async def scrape_job_page(url):
    # try static HTML first
    try:
        html = requests.get(url, timeout=15).text
        jobs = extract_jobs_from_html(html, url)
        if jobs:
            return jobs
    except:
        pass

    # fallback to playwright
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto(url, timeout=60000)
            html = await page.content()
            await browser.close()
            return extract_jobs_from_html(html, url)
    except:
        return []
