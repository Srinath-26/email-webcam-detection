import os
import smtplib
import mimetypes
from email.message import EmailMessage

PASSWORD = os.environ["EMAIL_PASSWORD"]
SENDER = os.environ["EMAIL_SENDER"]
RECEIVER = os.environ["EMAIL_RECEIVER"]
def send_email(image_path):
    print("send_email function started")
    email_message = EmailMessage()
    email_message["Subject"] = "New customer showed up!"
    email_message.set_content("Hey, we just saw a new customer!")

    with open(image_path, "rb") as file:
        content = file.read()
    mime_type, _ = mimetypes.guess_type(image_path)
    if mime_type is None or not mime_type.startswith("image/"):
        raise ValueError("The attachment must have a recognized image file extension.")
    maintype, subtype = mime_type.split("/", 1)
    email_message.add_attachment(content, maintype=maintype, subtype=subtype,
                                 filename=os.path.basename(image_path))

    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(SENDER, PASSWORD)
    gmail.sendmail(SENDER, RECEIVER, email_message.as_string())
    gmail.quit()
    print("send_email function ended")


if __name__ == "__main__":
    send_email(image_path="images/19.png")
