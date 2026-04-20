import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import face_recognizer


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="face_attendance"
    )


def get_subjects_for_teacher(teacher_name):
    try:
        db = connect_db()
        cursor = db.cursor()

        cursor.execute(
            """
            SELECT subject_name
            FROM subjects
            WHERE teacher_name = %s
            ORDER BY subject_name
            """,
            (teacher_name,)
        )

        subjects = [row[0] for row in cursor.fetchall()]
        db.close()
        return subjects

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            f"Could not load subjects:\n{e}"
        )
        return []


def open_subject_window(teacher_name):
    root = tk.Tk()
    root.title("Subject Selection")
    root.geometry("400x420")
    root.resizable(False, False)

    teacher_label = tk.Label(
        root,
        text=f"Welcome {teacher_name} Ma'am",
        font=("Arial", 12, "bold")
    )
    teacher_label.pack(pady=10)

    year_label = tk.Label(
        root,
        text="Select Year:",
        font=("Arial", 12)
    )
    year_label.pack(pady=5)

    year = ["Third Year"]

    year_combobox = ttk.Combobox(
        root,
        values=year,
        font=("Arial", 12),
        state="readonly"
    )
    year_combobox.pack(pady=5)

    division_label = tk.Label(
        root,
        text="Select Division:",
        font=("Arial", 12)
    )
    division_label.pack(pady=5)

    divisions = ["Division A"]

    division_combobox = ttk.Combobox(
        root,
        values=divisions,
        font=("Arial", 12),
        state="readonly"
    )
    division_combobox.pack(pady=5)

    subject_label = tk.Label(
        root,
        text="Select Subject:",
        font=("Arial", 12)
    )
    subject_label.pack(pady=10)

    subjects = get_subjects_for_teacher(teacher_name)

    subject_combobox = ttk.Combobox(
        root,
        values=subjects,
        font=("Arial", 12),
        state="readonly"
    )
    subject_combobox.pack(pady=5)

    if not subjects:
        messagebox.showwarning(
            "No Subjects Found",
            f"No subjects are assigned to {teacher_name} in the subjects table."
        )

    def start_attendance():
        selected_year = year_combobox.get()
        selected_division = division_combobox.get()
        selected_subject = subject_combobox.get()

        if selected_year == "":
            messagebox.showwarning(
                "Warning",
                "Please select a year"
            )

        elif selected_division == "":
            messagebox.showwarning(
                "Warning",
                "Please select a division"
            )

        elif selected_subject == "":
            messagebox.showwarning(
                "Warning",
                "Please select a subject"
            )

        else:
            messagebox.showinfo(
                "Attendance Started",
                f"{selected_year} | {selected_division} | {selected_subject}"
            )

            root.destroy()
            print("Start Attendance button clicked")
            face_recognizer.recognize_face(selected_subject)

    start_button = tk.Button(
        root,
        text="Start Attendance",
        font=("Arial", 12),
        width=15,
        command=start_attendance
    )
    start_button.pack(pady=15)

    exit_button = tk.Button(
        root,
        text="Exit",
        font=("Arial", 12),
        width=10,
        command=root.destroy
    )
    exit_button.pack()

    root.mainloop()
