from database.db_connection import get_connection
from student import add_student, add_subject, add_marks
from analyzer import calculate_average, assign_grades, find_topper, weak_students
from models.ml_model import predict_performance
from visualiser import plot_average_marks
con = get_connection()
cursor=con.cursor()
while True:
    print("\n=====                                  STUDENT PERFORMANCE ANALYZER ML BASED USING PYTHON AND MYSQL                                   =====")
    print("1. Add Student")
    print("2. Add Subject")
    print("3. Add Marks")
    print("4. Calculate Average")
    print("5. Assign Grade")
    print("6. Find Topper")
    print("7. Weak Students")
    print("8. Predict Performance (ML)")
    print("9. Show Performance chart")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student(cursor,con)

    elif choice == "2":
        add_subject(cursor,con)

    elif choice == "3":
        add_marks(cursor,con)

    elif choice == "4":
        calculate_average(cursor)

    elif choice == "5":
        assign_grades(cursor)

    elif choice == "6":
        find_topper(cursor)

    elif choice == "7":
        weak_students(cursor)

    elif choice == "8":
        predict_performance(cursor)

    elif choice == "9":
       plot_average_marks(cursor)
    elif choice== "10":
        print("Exiting program...")
        break      
    else:
        print("Invalid choice! Try again.")