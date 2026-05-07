import sqlite3
import os

db_path = os.path.join("Database", "clientes.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(clientes)")
columns = cursor.fetchall()

for column in columns:
     print(column)
    
conn.close()