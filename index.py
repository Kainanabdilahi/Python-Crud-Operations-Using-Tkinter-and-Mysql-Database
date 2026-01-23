import tkinter as tk
from tkinter import messagebox
from config import get_db_connection

# ---------- DATABASE ----------
db = get_db_connection()
if db is None:
    messagebox.showerror("Error", "Database connection failed")
    exit()

cursor = db.cursor()

# ---------- FUNCTIONS ----------
def fetch_students():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT id, name, age, email FROM student_info")
    for row in cursor.fetchall():
        listbox.insert(tk.END, row)

def insert_student():
    if not entry_name.get() or not entry_age.get() or not entry_email.get():
        messagebox.showwarning("Warning", "All fields required")
        return

    cursor.execute(
        "INSERT INTO student_info (name, age, email) VALUES (%s,%s,%s)",
        (entry_name.get(), entry_age.get(), entry_email.get())
    )
    db.commit()
    fetch_students()
    clear_fields()

def update_student():
    cursor.execute(
        "UPDATE student_info SET name=%s, age=%s, email=%s WHERE id=%s",
        (entry_name.get(), entry_age.get(), entry_email.get(), entry_id.get())
    )
    db.commit()
    fetch_students()
    clear_fields()

def delete_student():
    cursor.execute(
        "DELETE FROM student_info WHERE id=%s",
        (entry_id.get(),)
    )
    db.commit()
    fetch_students()
    clear_fields()

def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_email.delete(0, tk.END)

def select_item(event):
    selected = listbox.curselection()
    if selected:
        data = listbox.get(selected)
        entry_id.delete(0, tk.END)
        entry_name.delete(0, tk.END)
        entry_age.delete(0, tk.END)
        entry_email.delete(0, tk.END)

        entry_id.insert(0, data[0])
        entry_name.insert(0, data[1])
        entry_age.insert(0, data[2])
        entry_email.insert(0, data[3])

# ---------- UI ----------
root = tk.Tk()
root.title("Student Manager")
root.geometry("750x450")
root.configure(bg="#f4f6f8")

FONT = ("Segoe UI", 11)
BTN_FONT = ("Segoe UI", 10, "bold")

# ---------- CARD ----------
card = tk.Frame(root, bg="white", padx=20, pady=20)
card.pack(pady=20)

tk.Label(card, text="Student Management", bg="white",
         font=("Segoe UI", 16, "bold")).grid(row=0, columnspan=4, pady=10)

# ---------- INPUTS ----------
labels = ["ID", "Name", "Age", "Email"]
entries = []

for i, label in enumerate(labels):
    tk.Label(card, text=label, bg="white", font=FONT).grid(row=i+1, column=0, sticky="w", pady=5)
    e = tk.Entry(card, font=FONT, width=25, relief="solid", bd=1)
    e.grid(row=i+1, column=1, pady=5, padx=10)
    entries.append(e)

entry_id, entry_name, entry_age, entry_email = entries

# ---------- BUTTONS ----------
btn_frame = tk.Frame(card, bg="white")
btn_frame.grid(row=5, columnspan=2, pady=15)

def modern_button(text, command, color):
    return tk.Button(
        btn_frame, text=text, command=command,
        bg=color, fg="white", font=BTN_FONT,
        relief="flat", padx=15, pady=5
    )

modern_button("Insert", insert_student, "#4CAF50").grid(row=0, column=0, padx=5)
modern_button("Update", update_student, "#2196F3").grid(row=0, column=1, padx=5)
modern_button("Delete", delete_student, "#F44336").grid(row=0, column=2, padx=5)
modern_button("Clear", clear_fields, "#9E9E9E").grid(row=0, column=3, padx=5)

# ---------- LIST ----------
listbox = tk.Listbox(
    root, width=95, height=8,
    font=("Consolas", 10),
    bg="white", relief="flat"
)
listbox.pack(pady=10)
listbox.bind("<<ListboxSelect>>", select_item)

fetch_students()

root.mainloop()




#### Crud Using Command line Only 

# from config import get_db_connection

# db = get_db_connection()

# cursor = db.cursor()

# Fetch data from the database

# cursor.execute("SELECT name, age FROM student_info")
# for name, age in cursor.fetchall():
#     print(name, age)

# Insert student info
# sql = "INSERT INTO student_info (name, age, email) VALUES (%s, %s, %s)"
# values = ("Naasir Bakaari", 22, "Bakaari@gmail.com")

# try:
#     cursor.execute(sql, values)
#     db.commit()
#     print("1 record inserted")
# except mysql.connector.Error as err:
#     print("Error:", err)


# Update student info
# sql = "UPDATE student_info SET name= %s, age = %s, email = %s WHERE id = %s"
# values = ("Hassan Ali",22, "Hassan@gmail.com", 5)

# try:
#     cursor.execute(sql, values)
#     db.commit()
#     print(cursor.rowcount, "record updated")
# except mysql.connector.Error as err:
#     print("Error:", err)

# Delete student info
# sql = "Delete from student_info where id=%s"
# values = (7,)

# try:
#     cursor.execute(sql, values)
#     db.commit()
#     print("record deleted!!!")
# except mysql.connector.Error as error:
#     print("Error:", error)
    

