import mysql.connector

# MySQL ki connect avvadam
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="tiger",
    database="student_db"
)

cursor = db.cursor()
cursor.execute("SELECT * FROM students")
print("--- Student Records ---")
for student in cursor.fetchall():
    print(f"ID: {student[0]} | Name: {student[1]} | Marks: {student[2]}")
