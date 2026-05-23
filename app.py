import project_database

print("""\n=====================\n
      Welcome to the Music studio management app!

      Menu:

      1) To add a new student           - press 1
      2) To add a new lesson            - press 2
      3) To get a report                - press 3
      4) To get a total earnings report - press 4
      5) To export your report to CSV   - press 5
      6) To quit                        - press Q

           =====================
      """)
while True:
    users_choice = input("What would you like to do now?")
    if users_choice.lower() =="q":
        break
    elif users_choice =="1":
        studentsname= input("What is the student's name?")
        studentsemail= input("what is the student's email?")
        lessonfee=int(input("What is the student's lesson fee?"))
        studentsinstrument= input("what is the student's instrument?")
        project_database.add_new_student(studentsname,studentsemail,lessonfee,studentsinstrument)
    elif users_choice =="2":
        full_list=project_database.get_student_id()
        print(full_list)
        studentid= input("What is the student's ID?")
        lessondate=input("What is the date? (type in YYYY-MM-DD)")
        lessonsearning=int(input("What is your earning from this lesson?"))
        lessonstheme=  input("What did you work on in thisi lesson?")
        lessonsrepertoire=input("What repertoire did you work on in this lesson?")
        project_database.add_new_lesson(studentid,lessondate,lessonsearning,lessonstheme,lessonsrepertoire)
    elif users_choice =="3":
        print("""Printing your report:
              ========================""")
        report=project_database.get_report()
        print(report)
    elif users_choice =="4":
        print("""Printing your total earnings:
              ========================""")
        earnings= project_database.get_total_earnings()
        print(earnings)     
    elif users_choice =="5":
        print("""Exporting your CSV:
              ========================""")
        project_database.export_to_csv()
        print("Your file is ready on the project's directory")


    else:
        print("Wrong input, please try again")
        continue    