import send_single_email
import send_bulk_emails


#main start
if __name__ == "__main__":
    print("select type emails send\n 1. single email send\n 2.bulu email send")
    choice = int(input("please select your type of mail send: "))
    #reciver_email = input("enter reciver email:")
    subject = input("enter subject:")
    body = input("enter body of an email:")
    if choice == 1:
        reciver_email = input("enter reciver email:")
    #send single mail function call
        send_single_email.single_sender(
            to_email= reciver_email,
            subject= subject,
            body= body
        )
    elif choice == 2:
        reciver_email_list = list(input("enter all  emails separated by comma:").split("."))
        #send bulk mails
        send_bulk_emails.send_bulk_emails(
            emails = reciver_email_list,
            subject= subject,
            body=body
        )

                                  
    print(f"email send successfully to{reciver_email}")