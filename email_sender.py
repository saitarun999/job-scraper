import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

load_dotenv()

EMAIL = os.getenv("EMAIL_USER")
PASS = os.getenv("EMAIL_PASS")


def send_email(job_list):
    if not job_list:
        return

    body = "Here are today's filtered US jobs:\n\n"

    for job in job_list:
        body += f"{job['title']}\n"
        body += f"{job['url']}\n"
        body += f"Posted: {job.get('posted_date')}\n"
        body += f"Location: {job.get('location')}\n\n"

    msg = MIMEMultipart()
    msg["Subject"] = "Daily US Software Engineering Jobs"
    msg["From"] = EMAIL
    msg["To"] = EMAIL

    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, PASS)
        server.send_message(msg)
