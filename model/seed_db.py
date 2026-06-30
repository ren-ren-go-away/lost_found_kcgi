import os
from database import get_connection

DATABASE_PATH = "model/lost_found.db"
SEED_FILE = "model/seed_demo.sql"


def seed_database():
    # Check if database exists
    if not os.path.exists(DATABASE_PATH):
        print("Error: Database does not exist.")
        print("Run init_db.py first.")
        return

    conn = get_connection()

    with open(SEED_FILE, "r") as file:
        conn.executescript(file.read())

    conn.commit()
    conn.close()

    print("Demo data seeded successfully.")


if __name__ == "__main__":
    seed_database()