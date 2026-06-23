import smtplib
from email.mime.text import MIMEText

EMAIL = "anuragdubeytest@gmail.com"
APP_PASSWORD = "hska xohn atts nlzd"

msg = MIMEText("Hello from Kafka + Spark pipeline!")

msg["Subject"] = "SMTP Test"
msg["From"] = EMAIL
msg["To"] = "your_personal_email@gmail.com"

server = smtplib.SMTP(
    "smtp.gmail.com",
    587
)

server.starttls()

server.login(
    EMAIL,
    APP_PASSWORD
)

server.sendmail(
    EMAIL,
    "anurag.dubey@gammaedge.io",
    msg.as_string()
)

server.quit()

print("Email sent successfully")