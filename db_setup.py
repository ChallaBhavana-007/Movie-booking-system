import sqlite3
import os


DATABASE_FOLDER = "database"
DATABASE_PATH = "database/movie_booking.db"


def create_database():

    if not os.path.exists(DATABASE_FOLDER):
        os.makedirs(DATABASE_FOLDER)

    # Delete old database if exists
    if os.path.exists(DATABASE_PATH):
        os.remove(DATABASE_PATH)

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    try:

        # Create tables
        with open("sql/schema.sql", "r") as file:
            schema = file.read()

        cursor.executescript(schema)

        # Insert sample data
        with open("sql/sample_data.sql", "r") as file:
            data = file.read()

        cursor.executescript(data)

        connection.commit()

        print("Database Created Successfully!")

    except sqlite3.Error as error:
        print("Database Error:", error)

    finally:
        connection.close()


create_database()