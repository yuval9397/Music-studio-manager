#חיבור לdb
import sqlite3
import pandas as pd
conn=sqlite3.connect('project_database.db')
cursor= conn.cursor()
#יצירת טבלאות

cursor.execute("""CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY,
student_name TEXT NOT NULL,
email TEXT NOT NULL,
fee INTEGER NOT NULL DEFAULT 0,
instrument TEXT NOT NULL);""")

cursor.execute("""CREATE TABLE IF NOT EXISTS lessons(
id INTEGER PRIMARY KEY,
student_id INTEGER NOT NULL,
lesson_date TEXT NOT NULL,
earning INTEGER NOT NULL DEFAULT 0,               
lesson_theme TEXT NOT NULL,
repertoire TEXT NOT NULL,
FOREIGN KEY (student_id) REFERENCES students(id));""")


#הוספת נתונים
def add_new_student(name,email,fee,instrument):
    cursor.execute("INSERT INTO students (student_name, email, fee, instrument) VALUES (?,?,?,?)", (name,email,fee,instrument))
    conn.commit()
def add_new_lesson(student_id,date,earning,theme,repertoire):
    cursor.execute("INSERT INTO lessons(student_id,lesson_date,earning,lesson_theme,repertoire) VALUES (?,?,?,?,?)",(student_id,date,earning,theme,repertoire))
    conn.commit()   

def get_student_id():
    cursor.execute("SELECT id,student_name,instrument FROM students")
    return cursor.fetchall()
#מיזוג טבלאות
def get_report():
    cursor.execute("SELECT student_name,instrument,lesson_date,earning,lesson_theme,repertoire FROM students JOIN lessons ON lessons.student_id = students.id")
    return cursor.fetchall()
def get_total_earnings():
    cursor.execute("SELECT SUM(earning) FROM lessons")
    result= cursor.fetchone()
    return result[0] if result[0] is not None else 0
#ייצוא
def export_to_csv():
    df= pd.DataFrame(get_report(), columns=['Student Name','Instrument','Lesson Date', 'Earning', 'Lesson Theme','Repertoire'])
    df.to_csv('CSV_report.csv',index=False)

