import mysql.connector

def connect_db():
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "",
        database = "church_system_db"
    )
    return connection