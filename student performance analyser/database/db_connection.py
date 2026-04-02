import mysql.connector
def get_connection():
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="!@#$%LaVaNyA123",
        database="performance_analyser"
    )
    return con

