import os
from model.database import get_db_connection

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SEED_FILE = os.path.join(BASE_DIR, "seed_demo.sql")


def seed_database():
    conn = get_db_connection()

    with open(SEED_FILE, "r") as file:
        conn.executescript(file.read())

    conn.commit()
    conn.close()

    print("Demo data seeded successfully.")


if __name__ == "__main__":
    seed_database()