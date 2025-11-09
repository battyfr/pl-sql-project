import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import psycopg2

conn = psycopg2.connect(
    dbname="student_db",
    user="postgres",
    password="123",
    host="localhost",
    port="5432"
)
cursor = conn.cursor()

root = tk.Tk()
root.title("Student Management System")
root.geometry("750x400")
root.configure(bg="#f0f4f7")

header = tk.Label(root, text="Student Management", font=("Helvetica", 16, "bold"), bg="#f0f4f7", fg="#2c3e50")
header.pack(pady=10)

main_frame = tk.Frame(root, bg="#f0f4f7")
main_frame.pack(fill="both", expand=True)

form_frame = tk.Frame(main_frame, bg="#f0f4f7")
form_frame.pack(side="left", padx=20, pady=10)

table_frame = tk.Frame(main_frame, bg="#f0f4f7")
table_frame.pack(side="right", padx=20, pady=10, fill="both", expand=True)

def create_labeled_entry(label_text, row):
    label = tk.Label(form_frame, text=label_text, bg="#f0f4f7", fg="#34495e", font=("Arial", 10))
    label.grid(row=row, column=0, padx=10, pady=5, sticky="w")
    entry = tk.Entry(form_frame, width=30)
    entry.grid(row=row, column=1, padx=10, pady=5)
    return entry

roll_entry = create_labeled_entry("Roll No", 0)
name_entry = create_labeled_entry("Name", 1)
age_entry = create_labeled_entry("Age", 2)
course_entry = create_labeled_entry("Course", 3)

columns = ("Roll No", "Name", "Age", "Course")
tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100, anchor="center")
tree.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")

def refresh_table():
    tree.delete(*tree.get_children())
    cursor.execute("SELECT * FROM students ORDER BY roll_no")
    for row in cursor.fetchall():
        tree.insert("", "end", values=row)

def add_student():
    roll_no = roll_entry.get()
    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    if not roll_no.isdigit():
        messagebox.showerror("Error", "Roll No must be a number.")
        return

    cursor.execute("SELECT * FROM students WHERE roll_no = %s", (roll_no,))
    if cursor.fetchone():
        messagebox.showerror("Error", f"Roll No {roll_no} already exists.")
        return

    cursor.execute("INSERT INTO students (roll_no, name, age, course) VALUES (%s, %s, %s, %s)",
                   (roll_no, name, age, course))
    conn.commit()
    refresh_table()
    messagebox.showinfo("Success", f"Student with Roll No {roll_no} added!")

def update_student():
    roll_no = simpledialog.askstring("Input", "Enter Roll No to update:")
    if not roll_no or not roll_no.isdigit():
        return
    new_name = simpledialog.askstring("Input", "New Name:")
    cursor.execute("UPDATE students SET name = %s WHERE roll_no = %s", (new_name, roll_no))
    conn.commit()
    refresh_table()
    messagebox.showinfo("Updated", f"Student with Roll No {roll_no} updated!")

def delete_student():
    roll_no = simpledialog.askstring("Input", "Enter Roll No to delete:")
    if not roll_no or not roll_no.isdigit():
        return
    cursor.execute("DELETE FROM students WHERE roll_no = %s", (roll_no,))
    conn.commit()
    refresh_table()
    messagebox.showinfo("Deleted", f"Student with Roll No {roll_no} deleted!")

button_frame = tk.Frame(form_frame, bg="#f0f4f7")
button_frame.grid(row=4, columnspan=2, pady=10)

def create_button(text, command, color):
    return tk.Button(button_frame, text=text, command=command, bg=color, fg="white", font=("Arial", 10), width=15)

create_button("Add Student", add_student, "#27ae60").grid(row=0, column=0, padx=5, pady=5)
create_button("Update Student", update_student, "#f39c12").grid(row=0, column=1, padx=5, pady=5)
create_button("Delete Student", delete_student, "#c0392b").grid(row=1, column=0, padx=5, pady=5)
create_button("Refresh Table", refresh_table, "#2980b9").grid(row=1, column=1, padx=5, pady=5)

refresh_table()
root.mainloop()
