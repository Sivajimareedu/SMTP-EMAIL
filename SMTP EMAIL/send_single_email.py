import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

#sender details
SENDER_EMAIL = "sivajimareedu0@gmail.com"
SENDER_PASSWORD = "cgry jxzd vekk pzxq"
# configurations
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587

# single sender function
def single_sender(to_email: str,subject: str, body:str = None):
    msg = MIMEMultipart()
    msg[ 'To'] = to_email
    msg['subject'] = subject
    msg[ 'From'] = SENDER_EMAIL
    msg.attach(MIMEText(body, 'plain '))

    #create server  connection
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
    #server login
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, to_email, msg.as_string())
        server.quit#close the server
    except Exception as e:
        print(f"Fail to send email to {to_email}. error: {e}")
        

