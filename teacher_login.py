import tkinter as tk
from tkinter import messagebox
import mysql.connector
import subject_selection


DEFAULT_TEACHERS = ["Meenal", "Vishaka", "Nidhi", "Pranita"]
DEFAULT_PASSWORD = "mmcc123"


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="face_attendance"
    )


def ensure_default_teachers(parent=None):
    try:
        db = connect_db()
        cursor = db.cursor()

        for teacher_name in DEFAULT_TEACHERS:
            cursor.execute(
                """
                SELECT teacher_id
                FROM teachers
                WHERE teacher_name = %s
                """,
                (teacher_name,)
            )

            if cursor.fetchone() is None:
                cursor.execute(
                    """
                    INSERT INTO teachers (teacher_name, password)
                    VALUES (%s, %s)
                    """,
                    (teacher_name, DEFAULT_PASSWORD)
                )

        db.commit()
        db.close()

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            f"Could not prepare teachers table:\n{e}",
            parent=parent
        )


def open_teacher_login():
    root = tk.Tk()
    root.title("Teacher Login")
    root.geometry("520x420")
    root.resizable(False, False)
    root.configure(bg="#f4efe6")

    ensure_default_teachers(root)

    header = tk.Frame(root, bg="#183153", height=110)
    header.pack(fill="x")

    tk.Label(
        header,
        text="AI Attendance System",
        font=("Georgia", 20, "bold"),
        fg="white",
        bg="#183153"
    ).pack(pady=(24, 4))

    tk.Label(
        header,
        text="Teacher Login",
        font=("Arial", 11),
        fg="#d8e4f2",
        bg="#183153"
    ).pack()

    card = tk.Frame(
        root,
        bg="white",
        bd=0,
        highlightthickness=1,
        highlightbackground="#d9d1c3",
        padx=30,
        pady=28
    )
    card.pack(padx=40, pady=35, fill="both", expand=True)

    tk.Label(
        card,
        text="Username",
        font=("Arial", 12, "bold"),
        fg="#183153",
        bg="white"
    ).pack(anchor="w", pady=(0, 6))

    username_entry = tk.Entry(
        card,
        font=("Arial", 12),
        relief="solid",
        bd=1
    )
    username_entry.pack(fill="x", ipady=7, pady=(0, 18))

    tk.Label(
        card,
        text="Password",
        font=("Arial", 12, "bold"),
        fg="#183153",
        bg="white"
    ).pack(anchor="w", pady=(0, 6))

    password_entry = tk.Entry(
        card,
        show="*",
        font=("Arial", 12),
        relief="solid",
        bd=1
    )
    password_entry.pack(fill="x", ipady=7, pady=(0, 24))

    def login():
        username = username_entry.get().strip()
        user_password = password_entry.get().strip()

        if username == "" or user_password == "":
            messagebox.showwarning(
                "Missing Details",
                "Please enter username and password",
                parent=root
            )
            return

        try:
            db = connect_db()
            cursor = db.cursor()

            cursor.execute(
                """
                SELECT teacher_name
                FROM teachers
                WHERE teacher_name = %s AND password = %s
                """,
                (username, user_password)
            )

            teacher = cursor.fetchone()
            db.close()

            if teacher:
                teacher_name = teacher[0]

                messagebox.showinfo(
                    "Login Success",
                    f"Welcome {teacher_name} Ma'am",
                    parent=root
                )

                root.destroy()
                subject_selection.open_subject_window(teacher_name)

            else:
                messagebox.showerror(
                    "Login Failed",
                    "Invalid Username or Password",
                    parent=root
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Teacher login failed:\n{e}",
                parent=root
            )

    button_row = tk.Frame(card, bg="white")
    button_row.pack(fill="x")

    tk.Button(
        button_row,
        text="Login",
        command=login,
        width=14,
        font=("Arial", 12, "bold"),
        bg="#c97b36",
        fg="white",
        activebackground="#b96d2a",
        activeforeground="white",
        relief="flat",
        cursor="hand2"
    ).pack(side="left")

    tk.Button(
        button_row,
        text="Exit",
        command=root.destroy,
        width=14,
        font=("Arial", 12, "bold"),
        bg="#183153",
        fg="white",
        activebackground="#10243d",
        activeforeground="white",
        relief="flat",
        cursor="hand2"
    ).pack(side="right")

    username_entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    open_teacher_login()
