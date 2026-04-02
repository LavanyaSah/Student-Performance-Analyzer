def calculate_average(cursor):
    query=("SELECT S.roll_no,s.stu_name ,AVG(m.marks) FROM students s JOIN marks m ON s.roll_no=m.roll_no GROUP BY s.roll_no,s.stu_name")
    cursor.execute(query)
    result=cursor.fetchall()
    print("average marks:")
    for row in result:
        print("roll no:",row[0],"name:",row[1],"average:",row[2])
def assign_grades(cursor):
    query=("SELECT s.roll_no,s.stu_name, AVG(m.marks) FROM students s JOIN marks m ON s.roll_no=m.roll_no GROUP BY s.roll_no,s.stu_name")
    cursor.execute(query)
    result=cursor.fetchall()
    print("Grades")
    for roll_no,stu_name, avg in result:
        if avg>=80:
            grade="A"
        elif avg>=60:
            grade="B"
        elif avg>=40:
            grade="C"
        else:
            grade="Fail"
        print("roll_no:",roll_no,"name:", stu_name,"Grade:",grade)
def find_topper(cursor):
    query = """SELECT s.roll_no, s.stu_name, AVG(m.marks) AS avg_marks FROM
    students s JOIN marks m ON s.roll_no = m.roll_no 
    GROUP BY s.roll_no, s.stu_name ORDER BY avg_marks DESC 
    LIMIT 1"""
    cursor.execute(query)
    topper = cursor.fetchone()
    print("Topper")
    print("Roll_no:", topper[0], "Name:", topper[1], "Average:", topper[2])
def weak_students(cursor):
    query = """
    SELECT s.roll_no, s.stu_name, AVG(m.marks) AS avg_marks
    FROM students s
    JOIN marks m ON s.roll_no = m.roll_no
    GROUP BY s.roll_no, s.stu_name
    HAVING avg_marks < 40
    """
    cursor.execute(query)
    result = cursor.fetchall()

    print("Weak Students:")
    for row in result:
        print("Roll_no:", row[0], "Name:", row[1], "Average:", row[2])
def subject_wise_marks(cursor):
    query = """
    SELECT s.stu_name, sub.subject_name, m.marks
    FROM students s
    JOIN marks m ON s.roll_no = m.roll_no
    JOIN subjects sub ON m.subject_id = sub.subject_id
    """
    cursor.execute(query)
    result = cursor.fetchall()
    print("Subject-wise Marks")
    for row in result:
        print("Name:", row[0], "Subject:", row[1], "Marks:", row[2])