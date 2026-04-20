import tkinter as tk
from tkinter import messagebox
import face_capture


def open_student_registration():
    root = tk.Tk()
    root.title("Student Registration")
    root.geometry("560x520")
    root.resizable(False, False)
    root.configure(bg="#f4efe6")

    header = tk.Frame(root, bg="#2f5d50", height=120)
    header.pack(fill="x")

    tk.Label(
        header,
        text="Student Registration",
        font=("Georgia", 20, "bold"),
        fg="white",
        bg="#2f5d50"
    ).pack(pady=(26, 4))

    tk.Label(
        header,
        text="Save student details and start face capture",
        font=("Arial", 11),
        fg="#ddeee8",
        bg="#2f5d50"
    ).pack()

    card = tk.Frame(
        root,
        bg="white",
        highlightthickness=1,
        highlightbackground="#d9d1c3",
        padx=30,
        pady=28
    )
    card.pack(padx=40, pady=28, fill="both", expand=True)

    tk.Label(
        card,
        text="Roll Number",
        font=("Arial", 12, "bold"),
        fg="#2f5d50",
        bg="white"
    ).pack(anchor="w", pady=(0, 6))

    roll_no_entry = tk.Entry(card, font=("Arial", 12), relief="solid", bd=1)
    roll_no_entry.pack(fill="x", ipady=7, pady=(0, 18))

    tk.Label(
        card,
        text="Student Name",
        font=("Arial", 12, "bold"),
        fg="#2f5d50",
        bg="white"
    ).pack(anchor="w", pady=(0, 6))

    student_name_entry = tk.Entry(card, font=("Arial", 12), relief="solid", bd=1)
    student_name_entry.pack(fill="x", ipady=7, pady=(0, 24))

    info_text = (
        "Press Start Face Capture to save the student in MySQL, "
        "start face capture, and store the captured image path "
        "inside the students table."
    )

    tk.Label(
        card,
        text=info_text,
        font=("Arial", 10),
        fg="#5e6b66",
        bg="white",
        justify="left",
        wraplength=420
    ).pack(anchor="w", pady=(0, 24))

    def start_face_capture():
        roll_no = roll_no_entry.get().strip()
        student_name = student_name_entry.get().strip()

        if roll_no == "" or student_name == "":
            messagebox.showwarning(
                "Missing Details",
                "Please enter roll number and student name",
                parent=root
            )
            return

        try:
            saved_image_path = face_capture.save_student_and_capture(
                roll_no,
                student_name
            )

            messagebox.showinfo(
                "Registration Success",
                "Student details and face capture saved successfully.",
                parent=root
            )

            if saved_image_path:
                print("Saved face image path:", saved_image_path)

            root.destroy()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Could not save student:\n{e}",
                parent=root
            )

    button_row = tk.Frame(card, bg="white")
    button_row.pack(fill="x", pady=(8, 0))

    tk.Button(
        button_row,
        text="Start Face Capture",
        command=start_face_capture,
        width=18,
        font=("Arial", 12, "bold"),
        bg="#2f5d50",
        fg="white",
        activebackground="#264b41",
        activeforeground="white",
        relief="flat",
        pady=8,
        cursor="hand2"
    ).pack(side="left")

    tk.Button(
        button_row,
        text="Exit",
        command=root.destroy,
        width=14,
        font=("Arial", 12, "bold"),
        bg="#9a4d39",
        fg="white",
        activebackground="#873f2d",
        activeforeground="white",
        relief="flat",
        pady=8,
        cursor="hand2"
    ).pack(side="right")

    roll_no_entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    open_student_registration()
