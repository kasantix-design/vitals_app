# app/email.py

import os
import sendgrid
from sendgrid.helpers.mail import Mail as SGMail

def send_email(to_email, subject, content):
    sg = sendgrid.SendGridAPIClient(api_key=os.getenv("SENDGRID_API_KEY"))

    email = SGMail(
        from_email="dinbekreftede@epost.no",  # Bytt denne!
        to_emails=to_email,
        subject=subject,
        html_content=content
    )

    try:
        response = sg.send(email)
        print(f"E-post sendt med status: {response.status_code}")
        return response.status_code
    except Exception as e:
        print("⚠️ Feil ved sending:", e)
        return None


