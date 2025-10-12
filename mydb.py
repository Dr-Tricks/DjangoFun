 
import mysql.connector

dataBase = mysql.connector.connect(
	host = 'localhost',
	user = 'root',
	passwd = 'ra1di2tr3fl4'
	
	)

cursorObject = dataBase.cursor()

cursorObject.execute("CREATE DATABASE Student_app")

print("All Done!")