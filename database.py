import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="eventdb"
)

cursor = conn.cursor()

# LOGIN
def check_user(username,password):
    query = "SELECT * FROM users WHERE username=%s AND password=%s"
    cursor.execute(query,(username,password))
    return cursor.fetchone()

# ADD EVENT
def add_event(name,date,location,price,image):
    query = "INSERT INTO events(name,date,location,price,image) VALUES(%s,%s,%s,%s,%s)"
    cursor.execute(query,(name,date,location,price,image))
    conn.commit()

# VIEW EVENTS
def view_events():
    cursor.execute("SELECT * FROM events")
    return cursor.fetchall()

# BOOK EVENT
def book_event(customer,event_id,contact,payment):
    query = "INSERT INTO bookings(customer,event_id,contact,payment) VALUES(%s,%s,%s,%s)"
    cursor.execute(query,(customer,event_id,contact,payment))
    conn.commit()

# VIEW BOOKINGS
def view_bookings():
    cursor.execute("SELECT * FROM bookings")
    return cursor.fetchall()

# REVENUE
def total_revenue():
    cursor.execute("SELECT SUM(payment) FROM bookings")
    result = cursor.fetchone()
    return result[0]

# ASSIGN EMPLOYEE
def assign_employee(event_id,employee):
    query = "INSERT INTO assignments(event_id,employee) VALUES(%s,%s)"
    cursor.execute(query,(event_id,employee))
    conn.commit()

    