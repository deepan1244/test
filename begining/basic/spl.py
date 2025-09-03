import sqlite3

conn = sqlite3.connect('mydatabase.db')

cursor = conn.cursor()

cursor.execute('''
                CREATE TABLE IF NOT EXISTS USER (
                    id INTEGER PRIMARY KEY,
                    usernamee TEXT NOT NULL,
                    age INTEGER,
                    email TEXT UNIQUE
                )
    ''')

cursor.execute("INSERT INTO USERS (username, age, email) VALUES (''Alice',30,'alice@example.com)")

users = [
    ('Bob',25,'bob@example.com'),
    ('Charlie', 35, 'charlie@example.com')

]
cursor.execuitemany ("INSERT INTO users (username,age,email) VALUES (?, ? , ?)", users)

conn.commit()

cursor.execute("SELECT *FROM users")
rows = cursor.fetchall()
for row in rows:
    print(row)
    
cursor.execute("SELECT *FROM users WHERE age > 30 ")
filtered_row

cursor.execute("DELETE FROM users WHERE username = 'Bob ")
conn.commit()