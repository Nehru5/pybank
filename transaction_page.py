import mysql.connector
import smtplib
from email.mime.text import MIMEText
import time

t = time.localtime(time.time())
localtime = time.asctime(t)
strs = "Current time: " + time.asctime(t)

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Nehruraja@12345",
    database="pybank_project"
)

cursor = connection.cursor()

access = """
SELECT user_id, user_name, acc_no, Email, balance FROM account_holders;
"""

update = """
UPDATE account_holders
SET balance = %s
WHERE user_id = %s;
"""

try:
    cursor.execute(access)
    fetch = cursor.fetchall()

    inputs = int(input("Enter the account number to view details: "))
    
    for i in fetch:
        user_id, user_name, acc_no, Email, balance = i
        if inputs == acc_no:
            print(f"User ID: {user_id}")
            print(f"User Name: {user_name}")
            print(f"Account Number: {acc_no}")
            print(f"Email: {Email}")
            print(f"Balance: {balance}")
            
            choose = int(input("Enter the account number to transfer money to: "))
            
            for j in fetch:
                splitted_acc_no = str(acc_no).split("2535")
                target_user_id, target_user_name, target_acc_no, target_Email, target_balance = j
                if choose == target_acc_no:
                    add = int(input("Enter the amount to transfer: "))
                    
                    sender_mail = "manojkngowda0809@gmail.com"
                    email_password = "yvpa ahgd dpav kdmz"
                    
                    if balance < add:
                        raise Exception(f"Insufficient funds! You only have {balance} available.")

                    new_balance_sender = balance - add
                    new_balance_receiver = target_balance + add

                    cursor.execute(update, (new_balance_sender, user_id))
                    connection.commit()

                    cursor.execute(update, (new_balance_receiver, target_user_id))
                    connection.commit()

                    server = smtplib.SMTP("smtp.gmail.com", 587)
                    server.starttls()
                    server.login(sender_mail, email_password)
                    
                    subject_receiver = "Amount Credited"
                    body_receiver = f"An amount of INR {add} has been credited to your account xxxx{str(target_acc_no)[-4:]}. Your total balance is {new_balance_receiver}. {strs}"
                    msg_receiver = MIMEText(body_receiver)
                    msg_receiver["Subject"] = subject_receiver
                    msg_receiver["From"] = sender_mail
                    msg_receiver["To"] = target_Email
                    server.send_message(msg_receiver)

                    subject_sender = "Amount Deducted"
                    body_sender = f"An amount of INR {add} has been deducted from your account xxxx{str(acc_no)[-4:]}. Your new balance is {new_balance_sender}. {strs}"
                    msg_sender = MIMEText(body_sender)
                    msg_sender["Subject"] = subject_sender
                    msg_sender["From"] = sender_mail
                    msg_sender["To"] = Email
                    server.send_message(msg_sender)

                    print("Emails sent successfully!")

                    print(f"Transferred {add} to account {target_acc_no}.")
                    print(f"Your new balance is: {new_balance_sender}")
                    break
            else:
                print("Account number not found!")
            break
    else:
        print("Account number not found!")

except Exception as e:
    print(f"Error: {e}")

finally:
    cursor.close()
    connection.close()
