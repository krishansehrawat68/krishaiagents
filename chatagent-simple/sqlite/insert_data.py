import sqlite3

conn= sqlite3.connect("database.db")

cursor= conn.cursor()

users = [
    ("Surbhi", "surbhi@gmail.com", 34),
    ("Krishan", "krishan@gmail.com", 33),
    ("Atharv", "atharv@gmail.com", 6),
    ("Vedant", "vedant@gmail.com", 2)
]

cursor.executemany(
    """
    INSERT INTO users( name, email, age)
    VALUES (?,?,?)
""", users
)

conn.commit()

conn.close()

print("Record inserted successfully")