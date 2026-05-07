import mysql.connector

# Connect to MySQL server (not tied to a specific database yet)
mydb = mysql.connector.connect(
    host="localhost",
    user="appuser",
    password="strongpass"
)

cursor = mydb.cursor()

# Show all databases
cursor.execute("SHOW DATABASES")
for db in cursor:
    print(db)

