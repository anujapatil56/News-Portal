import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="AP26@anu",
    database="collegeap"
)

mycursor = mydb.cursor()

print("Database Connected Successfully!")

mycursor.execute("SHOW DATABASES")

for db in mycursor:
    print(db)

mycursor.execute("SHOW TABLES")

for table in mycursor:
    print(table)