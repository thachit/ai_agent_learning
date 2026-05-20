import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

from agents import function_tool
from typing import Dict

SENDGRID_API_KEY = os.environ.get("SENDGRID_API_KEY")

FROM_EMAIL = "nguyencothach1989@gmail.com"
TO_EMAIL = "nguyencothach1989@yahoo.com"

@function_tool
def send_mail(subject: str, html_body: str) -> Dict[str, str]:
    """ Send out an email with the given subject and HTML body """
    print(f"\n\n[send_email] subject = {subject}")
    print(f"\n\n[send_email] html_body = {html_body[0:200]}...")
    mail = Mail(
        from_email=FROM_EMAIL,
        to_emails=[TO_EMAIL],
        subject=subject,
        html_content=html_body
    )

    try:
        sg = SendGridAPIClient(api_key=SENDGRID_API_KEY)
        response = sg.send(mail)
        print(f"Status Code: {response.status_code}")
        return "Email sent successfully"
    except Exception as e:
        print(e)
        return f"Email sent unsuccessfully with error: {e}"