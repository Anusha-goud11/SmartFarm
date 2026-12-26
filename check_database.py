import sqlite3

connection = sqlite3.connect("database/smartfarm.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM sensor_readings")

rows = cursor.fetchall()

print("\nSensor Readings:")
print("----------------")

for row in rows:
    print(row)

connection.close()