def add_student(cursor,con):
    roll_no=int(input("enter roll number:"))
    stu_name=input("enter student name:")
    class_name=input("enter class:")
    section=input("enter section:")
    query="INSERT INTO students (roll_no, stu_name, class,section) VALUES (%s,%s,%s,%s)"
    values=(roll_no,stu_name,class_name,section)
    cursor.execute(query,values)
    con.commit()
    print("student added successfully")
def add_subject(cursor,con):
    subject_id=input("enter subject id:")
    subject_name=input("enter subject name:")
    query=("insert into subjects (subject_id,subject_name) values(%s,%s)")
    cursor.execute(query,(subject_id,subject_name))
    con.commit()
    print("subject added successfully")
def add_marks(cursor,con):
    roll_no=int(input("enter the rollno:"))
    subject_id=input("enter subject id:")
    test_type=input("enter test type:")
    marks=input("enter marks out of 100:")
    exam_date=input("enter exam date (YYYY-MM-DD):")    
    query=("INSERT INTO marks (roll_no,subject_id,test_type,marks,exam_date) values (%s,%s,%s,%s,%s)")
    cursor.execute(query,(roll_no,subject_id,test_type,marks,exam_date))
    con.commit()
    print("Marks Added Successfully")

