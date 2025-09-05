import send_single_email

#create send email send 
def send_bulk_emails(emails:list, subject:str, body:str):
    for to_email in emails:
        try:
            send_single_email.single_sender(
                to_email= to_email,
                subject= subject,
                body= body
            )
            print(f"email sendsuccessfully to {to_email}")
        except Exception as e:
            print(f"Fail to send email to {to_email}. error: {e}")