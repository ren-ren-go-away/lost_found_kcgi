import sqlite3

DATABASE_NAME = "model/lost_found.db"


def get_connection():
    conn = sqlite3.connect(DATABASE_NAME)

    # Allows rows to be accessed like dictionaries
    conn.row_factory = sqlite3.Row

    return conn