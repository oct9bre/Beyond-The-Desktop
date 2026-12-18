# SQLite in Python — Reference

The `sqlite3` module is built into Python — a database costs you one `import`.

## 1. Connect to Database

```python
import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()
```

Think of it as:

```text
Database file
    ↓
Connection
    ↓
Cursor
    ↓
Execute SQL
```

---

## 2. Create Table

SQL:

```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT
);
```

Python:

```python
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT
)
""")

conn.commit()
```

---

## 3. Insert One Row

SQL:

```sql
INSERT INTO books(title, author)
VALUES ('1984', 'George Orwell');
```

Python:

```python
cursor.execute("""
INSERT INTO books(title, author)
VALUES (?, ?)
""", ("1984", "George Orwell"))

conn.commit()
```

### Why `?`

Never do:

```python
cursor.execute(
    f"INSERT INTO books VALUES ('{title}')"
)
```

Use placeholders:

```python
cursor.execute(
    "INSERT INTO books(title) VALUES (?)",
    (title,)
)
```

---

## 4. Insert Many Rows (Seeding)

```python
books = [
    ("1984", "George Orwell"),
    ("Dune", "Frank Herbert"),
    ("Foundation", "Isaac Asimov")
]

cursor.executemany("""
INSERT INTO books(title, author)
VALUES (?, ?)
""", books)

conn.commit()
```

This is the most common way to seed databases.

---

## 5. Select Everything

SQL:

```sql
SELECT * FROM books;
```

Python:

```python
cursor.execute("SELECT * FROM books")

rows = cursor.fetchall()

for row in rows:
    print(row)
```

Output:

```python
(1, '1984', 'George Orwell')
(2, 'Dune', 'Frank Herbert')
```

---

## 6. Select One Row

```python
cursor.execute(
    "SELECT * FROM books WHERE id = ?",
    (1,)
)

book = cursor.fetchone()

print(book)
```

---

## 7. WHERE

SQL:

```sql
SELECT * FROM books
WHERE author = 'George Orwell';
```

Python:

```python
cursor.execute("""
SELECT *
FROM books
WHERE author = ?
""", ("George Orwell",))

rows = cursor.fetchall()
```

---

## 8. Update

SQL:

```sql
UPDATE books
SET title = 'Animal Farm'
WHERE id = 1;
```

Python:

```python
cursor.execute("""
UPDATE books
SET title = ?
WHERE id = ?
""", ("Animal Farm", 1))

conn.commit()
```

---

## 9. Delete

SQL:

```sql
DELETE FROM books
WHERE id = 1;
```

Python:

```python
cursor.execute("""
DELETE FROM books
WHERE id = ?
""", (1,))

conn.commit()
```

---

## 10. Count Rows

SQL:

```sql
SELECT COUNT(*)
FROM books;
```

Python:

```python
cursor.execute("""
SELECT COUNT(*)
FROM books
""")

count = cursor.fetchone()[0]

print(count)
```

---

## 11. Aggregate Functions

```python
cursor.execute("""
SELECT
    COUNT(*),
    AVG(price),
    MAX(price),
    MIN(price)
FROM books
""")

result = cursor.fetchone()
```

---

## 12. Create Foreign Key

```python
cursor.execute("""
CREATE TABLE authors (
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

cursor.execute("""
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author_id INTEGER,
    FOREIGN KEY(author_id)
        REFERENCES authors(id)
)
""")
```

---

## 13. Join Tables

SQL:

```sql
SELECT b.title, a.name
FROM books b
JOIN authors a
ON b.author_id = a.id;
```

Python:

```python
cursor.execute("""
SELECT b.title, a.name
FROM books b
JOIN authors a
ON b.author_id = a.id
""")

rows = cursor.fetchall()
```

---

## 14. Drop Table

```python
cursor.execute("""
DROP TABLE IF EXISTS books
""")

conn.commit()
```

---

## 15. Execute SQL File

schema.sql:

```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT
);
```

Python:

```python
with open("schema.sql") as f:
    cursor.executescript(f.read())

conn.commit()
```

Very useful for large schemas.

---

## 16. Row Factory (Recommended)

Instead of tuples:

```python
(1, "1984", "George Orwell")
```

Use dictionaries:

```python
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

cursor.execute("SELECT * FROM books")

for row in cursor.fetchall():
    print(row["title"])
```

---

## 17. Context Manager (Recommended)

Instead of manually closing:

```python
conn = sqlite3.connect("library.db")
...
conn.close()
```

Use:

```python
with sqlite3.connect("library.db") as conn:
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM books"
    )

    rows = cursor.fetchall()
```

SQLite automatically commits and closes.

---

## 18. Typical Project Structure

```text
project/
├── databases/
│   ├── library.db
│   ├── hospital.db
│   ├── game.db
│   └── water_resources.db
│
├── schema/
│   ├── library.sql
│   ├── hospital.sql
│   ├── game.sql
│   └── water_resources.sql
│
├── seed/
│   ├── library_seed.py
│   ├── hospital_seed.py
│   └── game_seed.py
│
└── main.py
```

---

## The 90% Formula

You'll write this pattern over and over:

```python
import sqlite3

with sqlite3.connect("database.db") as conn:
    cursor = conn.cursor()

    cursor.execute(SQL_QUERY, PARAMETERS)

    conn.commit()

    rows = cursor.fetchall()
```

The methods you'll use most are:

```python
sqlite3.connect()

cursor.execute()

cursor.executemany()

cursor.executescript()

cursor.fetchone()

cursor.fetchall()

conn.commit()

conn.close()
```

And the SQL you'll use most inside Python is:

```sql
CREATE TABLE
INSERT INTO
SELECT
WHERE
UPDATE
DELETE
JOIN
GROUP BY
COUNT
SUM
AVG
ORDER BY
LIMIT
```

Master those and you can build, seed, and query almost any SQLite project.
