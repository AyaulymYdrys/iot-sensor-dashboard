import sqlite3

conn = sqlite3.connect("sensor_data.db")
cursor = conn.cursor()

for row in cursor.execute("SELECT * FROM sensor_data"):
    print(row)

conn.close()
