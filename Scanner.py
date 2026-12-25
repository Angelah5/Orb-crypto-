import os
import smtplib
from datetime import datetime
from email.message import EmailMessage
from zoneinfo import ZoneInfo


def get_env(name: str, required: bool = True) -> str:
    value = os.environ.get(name, "").strip()
    if required and not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def send_email(subject: str, body: str) -> None:
    smtp_user = get_env("SMTP_USER")
    smtp_pass = get_env("SMTP_PASS").replace(" ", "")
    alert_email = os.environ.get("ALERT_EMAIL", "").strip() or smtp_user

    msg = EmailMessage()
    msg["From"] = smtp_user
    msg["To"] = alert_email
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as server:
        server.login(smtp_user, smtp_pass)
        server.send_message(msg)


def main() -> None:
    ny_now = datetime.now(ZoneInfo("America/New_York"))
    eat_now = datetime.now(ZoneInfo("Africa/Nairobi"))
    print(f"Running NY Forex ORB scan at {ny_now:%Y-%m-%d %H:%M %Z} / {eat_now:%H:%M %Z}")

    # Replace this placeholder check with your OHLCV/ORB/RSI/volume fetch logic.
    if os.environ.get("SEND_TEST_EMAIL", "").lower() == "true":
        send_email(
            subject="ORB Bot Test Alert",
            body=f"Test run succeeded at {eat_now:%Y-%m-%d %H:%M %Z} ({ny_now:%H:%M %Z}).",
        )
        print("Test email sent.")
    else:
        print("No signals triggered on this candle. No email sent.")


if __name__ == "__main__":
    main()
