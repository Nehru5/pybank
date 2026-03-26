import mysql.connector

connection = mysql.connector.connect(
host = "localhost",
user = "root",
password = "Nehruraja@12345",
database = "pybank_project"
    );

cursor=connection.cursor()
sql_table = """
create table Account_holders(
user_id int primary key,
user_name varchar(300),
DOB date,
Acc_type varchar(50),
Acc_no bigint unique,
Password varchar(300),
Opening_date date,
Mob_number bigint,
Email varchar(250) unique,
Address varchar(500),
Balance decimal(10,2)
);
"""
try:
    cursor.execute(sql_table)
    connection.commit()
    print("Database created successfully...")
except Exception as e:
    print(f"Error: {e}")
finally:
    cursor.close()
    connection.close()
