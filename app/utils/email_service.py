import os
import smtplib
from email.mime.text import MIMEText


def send_budget_alert_email(receiver_email: str, user_name: str, category: str, message: str):

    sender_email = os.getenv("EMAIL_ADDRESS")
    sender_password = os.getenv("EMAIL_PASSWORD")

    subject = "Budget Alert"

    body = f"""
Hi {user_name},

{message}

Category: {category}

Please review your recent expenses.

Expense Tracker System
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        # connect gmail smtp server and send email
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)

        server.login(sender_email, sender_password)

        server.sendmail(sender_email, receiver_email, msg.as_string())

        server.quit()

        print("Email alert sent successfully")

    except Exception as e:

        print("Email sending failed:", e)