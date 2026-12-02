import sqlite3

conn = sqlite3.connect('backend/users.db')
for row in conn.execute('SELECT id, login, salt, password FROM users'):
    print(row)
conn.close()