import tkinter as tk
from tkinter import messagebox
import sqlite3

#Database connect
conn=sqlite3.connect("student.db")
cursor=conn.cursor()

#Table create
cursor.execute("""CREATE TABLE IF NOT EXISTS students(
             name TEXT,
             age TEXT,
             course TEXT  
               )"""
        )
conn.commit()

#Function to Add details of Student
def add_student():
    name=name_entry.get()
    age=age_entry.get()
    course=course_entry.get()

    if name=="" or age=="" or course=="":
        messagebox.showwarning("Warning!!!","All fields are required!")
        return
    cursor.execute("INSERT INTO students (name,age,course) VALUES(?,?,?)",(name,age,course))
    conn.commit()
    update_list()
    clear_fields()
    messagebox.showinfo("Success","Student details added Successfully!")
def view_student():
    update_list()
def search_student():
    name=name_entry.get()
    result_list.delete(0,tk.END)
    cursor.execute("SELECT * FROM students WHERE name LIKE?",('%' + name +'%',))
    rows=cursor.fetchall()
    for row in rows:
        result_list.insert(tk.END,row)
    messagebox.showinfo("Result","Student details found")
def delete_student():
    name=name_entry.get()
    cursor.execute("DELETE FROM students WHERE name=?",(name,))
    conn.commit()
    update_list()
    messagebox.showinfo("Deleted","Student data deleted!!!")
        
def update_list():
    result_list.delete(0,tk.END)
    cursor.execute("SELECT * FROM students")
    rows=cursor.fetchall()
    for row in rows:
        result_list.insert(tk.END,row)

def clear_fields():
    name_entry.delete(0,tk.END)
    age_entry.delete(0,tk.END)
    course_entry.delete(0,tk.END)

# GUI Window
root=tk.Tk()
root.title("Student Management System")
root.geometry("400x500")

# Lable & Entries
tk.Label(root,text="Name").pack()
name_entry=tk.Entry(root)
name_entry.pack()

tk.Label(root,text="Age").pack()
age_entry=tk.Entry(root)
age_entry.pack()

tk.Label(root,text="Course").pack()
course_entry=tk.Entry(root)
course_entry.pack()

#Buttons
tk.Button(root,text="Add Student",command=add_student).pack(pady=5)
tk.Button(root,text="View Student",command=view_student).pack(pady=5)
tk.Button(root,text="Search Student",command=search_student).pack(pady=5)
tk.Button(root,text="Delete Student",command=delete_student).pack(pady=5)

#Listbox
result_list=tk.Listbox(root,width=50)
result_list.pack(pady=10)

root.mainloop()