from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from app.utils.logger import get_logger
from app.utils.retry import retry
from os import getenv

load_dotenv()

logger = get_logger("email-service")


SMTP_SERVER = getenv("SMTP_SERVER")
SMTP_PORT = int(getenv("SMTP_PORT"))

SENDER_EMAIL = getenv("SENDER_EMAIL")
APP_PASSWORD = getenv("APP_PASSWORD")

@retry(max_retries=5)
def send_email(
    recipient_email: str,
    subject: str,
    body: str
):
    logger.info(f"Sending email to={recipient_email}")

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = recipient_email

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)

        server.sendmail(
            SENDER_EMAIL,
            recipient_email,
            msg.as_string()
        )

    logger.info(
        f"Email successfully sent to={recipient_email}"
    )