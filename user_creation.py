import mysql.connector
import smtplib
from email.mime.text import MIMEText
import time

t = time.localtime(time.time())
localtime = time.asctime(t)
strs = "Current time: " + time.asctime(t)

connection = mysql.connector.connect(
host = "localhost",
user = "root",
password = "Nehruraja@12345",
database = "pybank_project"
    );

cursor=connection.cursor()

insert =  """
insert into account_holders
values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

user_id = int(input("Enter the id : "))
user_name = input("Enter the name : ")
DOB =input("Enter the DOB : ")
Acc_type = input("Enter the Account type : ")
ACC_no = int(input("Enter the Account number : "))
Password = input("Enter the password : ")
Opening_date = input("Enter the date of opening : ")
mob_number = int(input("Enter the mobile number : "))
Email = input ("Enter your Email : ")
Address = input("Enter your Address : ")
Deposit = int(input("Enter the Account Balance: "))

                 
try:
    cursor.execute(insert,(user_id,user_name,DOB,Acc_type,ACC_no,Password,Opening_date,mob_number,Email,Address,Deposit))
    connection.commit()
    sender_mail = "manojkngowda0809@gmail.com"
    sender_password = "yvpa ahgd dpav kdmz"
    receiver = Email
    subject = "Account Creation"
    body = f"Account created successfully in PyBank.{strs}\n\nYour account details\nUser ID: {user_id}\nUser Name: {user_name}\nAccount number: {ACC_no}\nOpening date: {Opening_date}\nDOB: {DOB}\nAddress: {Address}\nEmail: {Email}\nPhone No: {mob_number}\nPassword: {Password}\nInitial deposit: {Deposit}\n\n***Thank you for joining us!***"
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_mail
    msg["To"] = receiver
    print(f"\nAccount as been created successfully.\nName: {user_name}\nAccount number: {ACC_no}")
    server = smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(sender_mail,sender_password)
    server.send_message(msg)
    print("Mail sent successfully")
    print("\n\n****** Thank you for visiting PyBank ******")
except Exception as e:
    print(f"Error :{e}")
finally:
    cursor.close()
    connection.close()
    
