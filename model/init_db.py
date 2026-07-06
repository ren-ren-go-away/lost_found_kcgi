from database import get_db_connection

conn = get_db_connection()

with open("model/schema.sql", "r") as file:
    conn.executescript(file.read())

conn.commit()
conn.close()

print("Database initialized successfully.")