
import os
import smtplib
import ssl
from email.message import EmailMessage
from dotenv import load_dotenv

# Load email configuration from .env
load_dotenv()


def send_alert(subject, message):

    sender = os.getenv("ALERT_EMAIL_SENDER")
    password = os.getenv("ALERT_EMAIL_PASSWORD")
    receiver = os.getenv("ALERT_EMAIL_RECEIVER")

    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "465"))

    if not sender or not password or not receiver:
        print("Email alert not configured.")
        return False

    try:
        email = EmailMessage()
        email["From"] = sender
        email["To"] = receiver
        email["Subject"] = subject
        email.set_content(message)

        # Connect using secure SSL
        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            smtp_server,
            smtp_port,
            timeout=20,
            context=context
        ) as server:

            server.login(sender, password)
            server.send_message(email)

        print("Email alert sent successfully!")
        return True

    except Exception as error:
        print("Failed to send email alert:", error)
        return False
