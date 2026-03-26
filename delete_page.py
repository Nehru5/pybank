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

details_query = """
SELECT user_id, user_name, acc_no, Email FROM account_holders
"""

delete_query = """
DELETE FROM account_holders
WHERE user_id = %s
"""

try:
    cursor.execute(details_query)
    fetch = cursor.fetchall()
    
    print("Current account holders:")
    for record in fetch:
        print(record)

    entry = int(input("Enter user id to delete account: "))

    
    for record in fetch:
        user_id, user_name, acc_no, Email = record
        sender_mail = "manojkngowda0809@gmail.com"
        email_password = "yvpa ahgd dpav kdmz"
        receiver = Email
        subject = "Account Deletion"
        body = f"Dear user {user_name} your account has been deleted permanently.{strs}\n\nUser ID: {user_id}\nAccount number: {acc_no}\n\n***Thank you for Visiting***"
            
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = sender_mail
        msg["To"] = receiver
        if entry == user_id:
            suggest = input("Are you Sure to delete your account (Y/N): ")
            if suggest == "y" or suggest == "Y":
                cursor.execute(delete_query, (user_id,))
                connection.commit()
                print("Success: Account deleted.")

                server = smtplib.SMTP("smtp.gmail.com", 587)
                server.starttls()
                server.login(sender_mail, email_password)
                server.send_message(msg)
                print("Mail Sent Successfully......")
                break
            else:
                print("You Cancelled......")
                break

    else:
        print("Incorrect user id.")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    cursor.close()
    connection.close()



