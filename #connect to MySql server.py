#connect to MySql server
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="AP26@anu"
)

#check connection
if mydb.is_connected():
    print("connected to mysql successfully!")

#close connection
mydb.close()
print("connection closed.")