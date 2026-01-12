import requests
import sqlite3
import csv
import matplotlib.pyplot as plt
import json


url = "http://openlibrary.org/subjects/python.json?limit=5"
response = requests.get(url)
data = response.json()
books = data["works"]

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    title TEXT,
    author TEXT,
    year INTEGER
)
""")

for book in books:
    title = book.get("title", "N/A")
    authors = book.get("authors", [])
    author = authors[0]["name"] if authors else "Unknown"
    year = book.get("first_publish_year", None)

    cursor.execute(
        "INSERT INTO books VALUES (?, ?, ?)",
        (title, author, year)
    )

conn.commit()

cursor.execute("SELECT title, author, year FROM books")
rows = cursor.fetchall()
books_result = [{"Title": r[0], "Author": r[1], "Publication year": r[2]} for r in rows]
print("Books Data:\n", json.dumps(books_result, indent=2))


students_data = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78},
    {"name": "David", "score": 90}
]


average_score = sum([s["score"] for s in students_data]) / len(students_data)
print(f"\nAverage Score: {average_score:.2f}")


names = [s["name"] for s in students_data]
scores = [s["score"] for s in students_data]

plt.figure(figsize=(8,5))
plt.bar(names, scores, color='skyblue')
plt.axhline(average_score, color='red', linestyle='--', label=f'Average ({average_score:.2f})')
plt.title("Students Test Scores")
plt.xlabel("Students")
plt.ylabel("Scores")
plt.legend()
plt.show()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    name TEXT,
    email TEXT
)
""")


csv_file = "users.csv"  

try:
    with open(csv_file, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute(
                "INSERT INTO users VALUES (?, ?)",
                (row["name"], row["email"])
            )
    conn.commit()
except FileNotFoundError:
    print(f"\nCSV file '{csv_file}' not found. Skipping CSV import.")


cursor.execute("SELECT * FROM users")
users_rows = cursor.fetchall()
users_result = [{"name": r[0], "email": r[1]} for r in users_rows]
print("\nUsers Data from CSV:\n", json.dumps(users_result, indent=2))


conn.close()
