import mysql.connector
import smtplib
from email.mime.text import MIMEText
import time

# Get current time
current_time = time.strftime("%Y-%m-%d %H:%M:%S")
time_msg = f"Current time: {current_time}"

# Database connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Nehruraja@12345",
    database="pybank_project"
)

cursor = connection.cursor()

# Queries
SELECT_QUERY = """
SELECT user_id, user_name, acc_no, Email, balance FROM account_holders;
"""

UPDATE_QUERY = """
UPDATE account_holders
SET balance = %s
WHERE acc_no = %s;
"""

# Initialize server
server = None

try:
    cursor.execute(SELECT_QUERY)
    records = cursor.fetchall()

    # Input account number
    try:
        acc = int(input("Enter the account number: "))
    except ValueError:
        print("Invalid input! Account number must be numeric.")
        exit()

    for user_id, user_name, acc_no, Email, balance in records:
        if acc == acc_no:

            # Input deposit amount
            try:
                amount = int(input("Enter the amount to deposit: "))
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    break
            except ValueError:
                print("Invalid amount entered.")
                break

            # Email details
            sender_mail = "manojkngowda0809@gmail.com"
            password = "your_app_password_here"  # 🔒 replace with env variable in real apps
            receiver_mail = Email

            # Mask account number (last 4 digits)
            last_digits = str(acc_no)[-4:]

            subject = "Amount Deposit Notification"
            body = f"""
Hello {user_name},

An amount of INR {amount} has been successfully deposited to your account xxxx{last_digits}.

{time_msg}

Thank you for banking with us.

Regards,
PyBank
"""

            msg = MIMEText(body)
            msg["Subject"] = subject
            msg["From"] = sender_mail
            msg["To"] = receiver_mail

        
            new_balance = balance + amount
            cursor.execute(UPDATE_QUERY, (new_balance, acc_no))
            connection.commit()

            
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_mail, password)
            server.send_message(msg)

            print("\nMail sent successfully!")
            print("Amount deposited successfully!")
            print(f"New balance: {new_balance}")

            break
    else:
        print("Invalid Account Number.")

except mysql.connector.Error as db_err:
    print(f"Database error: {db_err}")

except Exception as e:
    print(f"An unexpected error occurred: {e}")

finally:
    cursor.close()
    connection.close()

    if server:
        server.quit()