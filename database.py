import mysql.connector

def connect_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="face_attendance"
        )

        if connection.is_connected():
            print("Connected to MySQL successfully!")

        return connection

    except mysql.connector.Error as err:
        print("Error:", err)