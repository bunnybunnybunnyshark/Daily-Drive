import os
import json
import smtplib
from datetime import date
from email.message import EmailMessage
from pathlib import Path

BASE_DIR = Path(__file__).parent

def load_quotes():
    with (BASE_DIR / "quotes.json").open(encoding="utf-8") as f:
        return json.load(f)

def choose_quote(quotes):
    # Rotate predictably so the same date always selects the same quote.
    return quotes[date.today().toordinal() % len(quotes)]

def build_message(item):
    today = date.today().strftime("%A, %B %d, %Y")
    return (
        f"DAILY DRIVE | {today}\n\n"
        f'"{item["quote"]}"\n\n'
        f"DAILY THOUGHT\n{item['thought']}\n\n"
        "One step today. Then another.\n"
        "— DAILY DRIVE"
    )

def send_email(body):
    sender = os.environ["EMAIL_SENDER"]
    recipient = os.environ["EMAIL_RECIPIENT"]
    app_password = os.environ["GMAIL_APP_PASSWORD"]

    msg = EmailMessage()
    msg["Subject"] = "Your Daily Drive"
    msg["From"] = sender
    msg["To"] = recipient
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, app_password)
        smtp.send_message(msg)

if __name__ == "__main__":
    quote = choose_quote(load_quotes())
    send_email(build_message(quote))
    print("Daily Drive email sent.")
