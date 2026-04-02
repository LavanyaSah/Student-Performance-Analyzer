import matplotlib.pyplot as plt

def plot_average_marks(cursor):
    query = """
    SELECT s.stu_name, AVG(m.marks)
    FROM students s
    JOIN marks m ON s.roll_no = m.roll_no
    GROUP BY s.roll_no
    """

    cursor.execute(query)
    data = cursor.fetchall()

    names = [row[0] for row in data]
    averages = [row[1] for row in data]

    plt.figure()
    plt.bar(names, averages)
    plt.xlabel("Students")
    plt.ylabel("Average Marks")
    plt.title("Student Average Performance")
    plt.show()