import sqlite3
conn=sqlite3.connect("student.db")
conn.execute('''CREATE TABLE "student" (
	"roll_no"	INTEGER UNIQUE,
	"name"	TEXT,
	"age"	INTEGER,
	"course"	TEXT,
	"address"	TEXT,
	PRIMARY KEY("roll_no" AUTOINCREMENT))
''')
conn.commit()

def addStudent():
    num=int(input("enter how many data you want to add: "))
    for i in range(num):

        st_name=input("enter your name: ")
        st_age =int(input("enter your age: "))
        st_course = input("enter your course: ")
        st_address = input("enter your address: ")
        try:
            conn.execute("insert into student(name,age,course,address) values(?,?,?,?)",(st_name,st_age,st_course,st_address))

            print("*****successfully inserted******")
        except Exception as e:
            print("Invalid entry and error is: ",e)
    conn.commit()

def viewStudent():
    data = conn.execute("SELECT * FROM student")

    rows = data.fetchall()

    if not rows:
        print("No data found")
        return

    print("\nRoll\tName\tAge\tCourse\tAddress")
    print("-" * 50)

    for i in rows:
        print(f"{i[0]}\t{i[1]}\t{i[2]}\t{i[3]}\t{i[4]}")

def updateStudent():
    try:
        st_roll=int(input("enter Roll Number: "))
        data=conn.execute("select * from student where roll_no=?",(st_roll,))
        row=data.fetchone()
        if not row:
            print("student not found")
            return
        print("previous data",row)

        st_name = input("enter your name: ")
        st_age = int(input("enter your age: "))
        st_course = input("enter your course: ")
        st_address = input("enter your address: ")

        conn.execute('''update student  set name=?, age=?, course=?,address=? where roll_no=?
        ''',(st_name,st_age,st_course,st_address,st_roll))
        conn.commit()
        print("Data Updated successfully!!!!")


    except Exception as e:
        print("enter valid roll no and error is ",e)


def deleteStudent():
    try:
        st_roll = int(input("enter Roll Number: "))
        data = conn.execute("select * from student where roll_no=?", (st_roll,))

        row=data.fetchone() #read one row
        if row is None:
            print("student not found!!!")
            return
        print("previous data:",row)

        choi=input("do yoy really want yo delete(Y/N)? ")
        if choi.upper()=="Y":
            conn.execute('''delete from student where roll_no=?''',(st_roll,))
            conn.commit()
            print("************data deleted successfully!!!**********")

        print("*********Remaining data********")
        viewStudent()
    except Exception as e:
        print("enter valid roll no and error is ",e)


def searchStudent():
    try:
        choices=int(input('''enter from which field you want to search:
        1. Roll no
        2. name
        3. age
        4. course
        5. address\n'''))
        if choices==1:
            st_roll = int(input("enter roll to search data: "))
            data = conn.execute(''' select * from student where roll_no=?''', (st_roll,))
            row = data.fetchone()

            if row is None:
                print("No student found with this roll number.")
                return

            print("\n--- Student Found ---")

            print(f"Roll    : {row[0]}")
            print(f"Name    : {row[1]}")
            print(f"Age     : {row[2]}")
            print(f"Course  : {row[3]}")
            print(f"Address : {row[4]}")
        elif choices==2:
            st_name = input("enter name to search data: ")
            data = conn.execute(''' select * from student where name=?''', (st_name,))

            row = data.fetchone()

            if row is None:
                print("No student found with this name.")
                return

            print("\n--- Student Found ---")

            print(f"Roll    : {row[0]}")
            print(f"Name    : {row[1]}")
            print(f"Age     : {row[2]}")
            print(f"Course  : {row[3]}")
            print(f"Address : {row[4]}")
        elif choices==3:
            st_age = int(input("enter age to search data: "))
            data = conn.execute(''' select * from student where age=?''', (st_age,))
            row = data.fetchone()

            if row is None:
                print("No student found with this age.")
                return

            print("\n--- Student Found ---")

            print(f"Roll    : {row[0]}")
            print(f"Name    : {row[1]}")
            print(f"Age     : {row[2]}")
            print(f"Course  : {row[3]}")
            print(f"Address : {row[4]}")
        elif choices==4:
            st_course = input("enter course to search data: ")
            data = conn.execute(''' select * from student where course=?''', (st_course,))

            row = data.fetchone()

            if row is None:
                print("No student found with this course.")
                return

            print("\n--- Student Found ---")

            print(f"Roll    : {row[0]}")
            print(f"Name    : {row[1]}")
            print(f"Age     : {row[2]}")
            print(f"Course  : {row[3]}")
            print(f"Address : {row[4]}")
        elif choices==5:
            st_address = input("enter address to search data: ")
            data = conn.execute(''' select * from student where address=?''', (st_address,))

            row = data.fetchone()

            if row is None:
                print(" No student found with this address.")
                return

            print("\n--- Student Found ---")

            print(f"Roll    : {row[0]}")
            print(f"Name    : {row[1]}")
            print(f"Age     : {row[2]}")
            print(f"Course  : {row[3]}")
            print(f"Address : {row[4]}")
        else:
            print("Invalid choice")
            return
    except Exception as e:
        print(f"student not found and error is: {e}")
while True:
    print('''
    ***********Student Management System************\n
    Select From (1-6):
    1. Add Students
    2. View Students
    3. Update Student
    4. Delete Student
    5. Search Student
    6. Exit
    ''')

    u_choice = int(input("Enter your choice: "))

    if u_choice == 1:
        addStudent()
    elif u_choice == 2:
        viewStudent()
    elif u_choice == 3:
        updateStudent()
    elif u_choice == 4:
        deleteStudent()
    elif u_choice == 5:
        searchStudent()
    elif u_choice == 6:
         break
    else:
        print("Invalid choice")


