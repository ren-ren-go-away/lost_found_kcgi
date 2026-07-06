from model.database import get_db_connection

def init_db():
    conn = get_db_connection()

    with open("model/schema.sql", "r") as file:
        conn.executescript(file.read())

    conn.commit()
    conn.close()

    print("Database initialized successfully.")


if __name__ == "__main__":
    init_db()