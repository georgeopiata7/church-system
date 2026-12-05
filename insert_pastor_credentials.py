
from db import connect_db
from werkzeug.security import generate_password_hash

#Take user input
username = input("Enter username: ")
email = input("Enter email: ")
password = input("Enter password: ")

#Hash the password entered
password = generate_password_hash(password)

#connect to database

connection = connect_db()
cursor = connection.cursor()

#Insert inputs into database

cursor.execute(
    "INSERT  INTO pastor_credentials(username, email, password) VALUES(%s, %s, %s) ", (username, email, password)
)
#Save changes
try:
    connection.commit()
    print("Pstor's credentials saved successfully")
except Exception as e:
    #Display error
    print("Registration failed")

finally:

    #close connection
    cursor.close()
    connection.close()