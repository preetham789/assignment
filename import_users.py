import csv
import sqlite3

csv_file = "users.csv"
db_name = "users.db"


def read_csv():
    users = []
    # read each row from the csv file
    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            users.append(row)
    return users


def create_table():
    conn = sqlite3.connect(db_name)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE
        )
    """)

    conn.commit()
    conn.close()


def insert_users(users):
    conn = sqlite3.connect(db_name)
    cur = conn.cursor()

    count = 0
    for user in users:
        name = user["name"].strip()
        email = user["email"].strip()

        # OR IGNORE skips duplicate emails
        cur.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )
        count = count + cur.rowcount

    conn.commit()
    conn.close()
    return count


def show_users():
    conn = sqlite3.connect(db_name)
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()

    print("Users in database:")
    for row in rows:
        print(row[0], row[1], "-", row[2])

    conn.close()


def main():
    try:
        users = read_csv()
        create_table()
        inserted = insert_users(users)
        print("Rows inserted:", inserted)
        show_users()
    except FileNotFoundError:
        print("CSV file not found:", csv_file)
    except KeyError as e:
        print("Missing column in CSV:", e)
    except sqlite3.Error as e:
        print("Database error:", e)


if __name__ == "__main__":
    main()