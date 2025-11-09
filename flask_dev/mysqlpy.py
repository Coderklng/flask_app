import mysql.connector

con = mysql.connector.connect(
    user="root",
    host="localhost",
    password="",
    database="student"
)

cursor = con.cursor()

cursor.execute("insert into register(name,age,city) values(%s,%s,%s)",("kartik",20,"Jaipur"))
con.commit()


cursor.close()
con.close()



