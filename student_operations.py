from db_config import get_connection

def add_student():
    conn=get_connection()   #Calls the connection function.
    cur=conn.cursor()   #create a cursor
    name=input("Enter Name: ")
    roll_no=input("Enter roll no: ")
    marks=int(input("Enter marks: "))
    query="INSERT INTO STUDENTS (name,roll_no,marks) VALUES (%s,%s,%s)"
    values=(name,roll_no,marks)
    cur.execute(query, values)   #execute the cursor
    conn.commit()
    conn.close()
    print("Student added successfully!")   
    
def view_student():
    conn=get_connection()
    cur=conn.cursor()
    query="SELECT * FROM STUDENTS"
    cur.execute(query)
    for row in cur.fetchall():
        print(row)
    conn.close()
    
def search_student():
    conn=get_connection()
    cur=conn.cursor()
    roll_no=input("Enter roll_no to search")
    query = "SELECT * FROM students WHERE roll_no = %s"
    cur.execute(query,(roll_no,))
    record=cur.fetchone()
    if record:
        print("Student found:",record)
    else:
        print("Student not found")
    conn.close()
    
def update_marks():
    conn=get_connection()
    cur=conn.cursor()
    roll_no=input("Enter update roll_no: ")
    marks=int(input("Enter new marks: "))
    query="UPDATE students SET marks=%s where roll_no=%s"
    values=(marks,roll_no)
    cur.execute(query,values)
    conn.commit()
    conn.close()
    print("Marks Updated successfully!")
    
def delete_student():
    conn=get_connection()
    cur=conn.cursor()
    roll_no=input("Enter roll no to delete: ")
    query="DELETE FROM STUDENTS WHERE roll_no=%s"
    cur.execute(query,(roll_no,))
    conn.commit()
    conn.close()
    print("Student deleted successfully!")
 