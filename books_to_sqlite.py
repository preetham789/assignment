import sqlite3
import requests

url = "https://openlibrary.org/search.json?q=computer+programming&limit=20"


def get_books():
    # get data from the API
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()
    docs = data.get("docs", [])

    books = []
    for doc in docs:
        title = doc.get("title", "Unknown")

        # author_name is a list, so join all authors with a comma
        authors = doc.get("author_name", [])
        if len(authors) > 0:
            author = ", ".join(authors)
        else:
            author = "Unknown"

        year = doc.get("first_publish_year")

        books.append({"title": title, "author": author, "publication_year": year})

    return books


def create_table():
    conn = sqlite3.connect("books.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER
        )
    """)

    conn.commit()
    conn.close()


def insert_books(books):
    conn = sqlite3.connect("books.db")
    cur = conn.cursor()

    # insert each book into the table
    for book in books:
        cur.execute(
            "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
            (book["title"], book["author"], book["publication_year"])
        )

    conn.commit()
    conn.close()


def show_books():
    conn = sqlite3.connect("books.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM books")
    rows = cur.fetchall()

    print("Stored books:")
    for row in rows:
        print(row[0], row[1], "by", row[2], "-", row[3])

    conn.close()


def main():
    try:
        books = get_books()
        create_table()
        insert_books(books)
        show_books()
    except requests.RequestException as e:
        print("API error:", e)
    except sqlite3.Error as e:
        print("Database error:", e)


if __name__ == "__main__":
    main()