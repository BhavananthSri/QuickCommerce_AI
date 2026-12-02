import mysql.connector
import os
from dotenv import load_dotenv


load_dotenv()



def connect_database():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        connection_timeout=10
    )

    return connection



if __name__ == "__main__":

    try:
        connection = connect_database()

        if connection.is_connected():
            print("Successfully connected to MySQL!")
            print("Database: quickcommerce")

        connection.close()

    except mysql.connector.Error as error:
        print("MySQL connection failed:", error)