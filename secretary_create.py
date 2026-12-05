from db import connect_db
from werkzeug.security import generate_password_hash
from getpass import getpass


#Get secretary details
username = input("Enter username: ")
email = input("Enter email: ")

#Get password without displaying it
password = getpass("Enter secretary password: ")

#Hash the password
password= generate_password_hash(password)

#Connect to database
connection = connect_db()
cursor = connection.cursor()

#insert secretary credentials to the database

cursor.execute("INSERT INTO secretary_credentials(username, email, password) VALUES (%s, %s, %s)", (username, email, password))
try:
    #Save changes
    connection.commit()
    print("Secretary account created successfully!")
except Exception as e:
    connection.rollback()
    print("Error", e)

finally:
    cursor.close()
    connection.close()









