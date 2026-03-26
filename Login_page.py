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
SELECT User_id,user_name, password, Email FROM account_holders;
"""

try:
    cursor.execute(access)
    fetch = cursor.fetchall()
    connection.commit()

    user_id = int(input("Enter the User ID: "))
    password = input("Enter the Password: ")

    for a, b, c, d in fetch:
        if user_id == a and password == c:
            print("Successfully logged in")

            sender_mail = "manojkngowda0809@gmail.com"
            email_password = "yvpa ahgd dpav kdmz"
            receiver = d
            subject = "Login Alert"
            body = f"Dear User {b}, you have successfully logged in to PyBank  {strs}."
            
            msg = MIMEText(body)
            msg["Subject"] = subject
            msg["From"] = sender_mail
            msg["To"] = receiver

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_mail, email_password)
            server.send_message(msg)

            print(f"Login alert email sent to {receiver}")
            break
    else:
        raise Exception("Invalid Username or Password")

except Exception as e:
    print(e)

finally:
    cursor.close()
    connection.close()
