import smtplib
from email.mime.text import MIMEText

def send_email_alert(subject, body):
    sender = "your_email@example.com"
    recipient = "recipient@example.com"
    password = "your_password"

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = recipient

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, recipient, msg.as_string())
    server.quit()

send_email_alert("Alert: Abnormal Behavior Detected", "An animal is showing signs of illness.")