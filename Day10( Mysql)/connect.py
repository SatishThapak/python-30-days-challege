import mysql.connector

mysql = mysql.connector.connect(
    host="localhost",
    user="appuser",
    password="strongpass",
    database="mydb"
)

print(mysql)
