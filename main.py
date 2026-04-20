import tkinter as tk
import teacher_login
import student_register


def open_dashboard():
    root = tk.Tk()
    root.title("AI Attendance System")
    root.geometry("760x520")
    root.resizable(False, False)
    root.configure(bg="#f6f1e8")

    hero = tk.Frame(root, bg="#12324a", height=170)
    hero.pack(fill="x")

    tk.Label(
        hero,
        text="AI Attendance System",
        font=("Georgia", 26, "bold"),
        fg="white",
        bg="#12324a"
    ).pack(pady=(36, 8))

    tk.Label(
        hero,
        text="Launch teacher attendance or student registration from one dashboard",
        font=("Arial", 12),
        fg="#dbe7f2",
        bg="#12324a"
    ).pack()

    content = tk.Frame(root, bg="#f6f1e8")
    content.pack(fill="both", expand=True, padx=34, pady=30)

    tk.Label(
        content,
        text="Choose an option to continue",
        font=("Arial", 15, "bold"),
        fg="#12324a",
        bg="#f6f1e8"
    ).pack(anchor="w", pady=(0, 18))

    cards = tk.Frame(content, bg="#f6f1e8")
    cards.pack(fill="x")

    teacher_card = tk.Frame(
        cards,
        bg="white",
        highlightthickness=1,
        highlightbackground="#d9d1c3",
        padx=24,
        pady=24
    )
    teacher_card.pack(side="left", fill="both", expand=True, padx=(0, 12))

    tk.Label(
        teacher_card,
        text="Teacher Login",
        font=("Georgia", 18, "bold"),
        fg="#12324a",
        bg="white"
    ).pack(anchor="w")

    tk.Label(
        teacher_card,
        text="Open the teacher panel to log in, choose a subject, and start attendance.",
        font=("Arial", 11),
        fg="#56636f",
        bg="white",
        justify="left",
        wraplength=260
    ).pack(anchor="w", pady=(10, 24))

    def launch_teacher_login():
        root.destroy()
        teacher_login.open_teacher_login()

    tk.Button(
        teacher_card,
        text="Open Teacher Login",
        command=launch_teacher_login,
        font=("Arial", 12, "bold"),
        bg="#c97b36",
        fg="white",
        activebackground="#b96d2a",
        activeforeground="white",
        relief="flat",
        padx=16,
        pady=10,
        cursor="hand2"
    ).pack(anchor="w")

    student_card = tk.Frame(
        cards,
        bg="white",
        highlightthickness=1,
        highlightbackground="#d9d1c3",
        padx=24,
        pady=24
    )
    student_card.pack(side="left", fill="both", expand=True, padx=(12, 0))

    tk.Label(
        student_card,
        text="Student Registration",
        font=("Georgia", 18, "bold"),
        fg="#12324a",
        bg="white"
    ).pack(anchor="w")

    tk.Label(
        student_card,
        text="Register a new student in MySQL and capture face images for training.",
        font=("Arial", 11),
        fg="#56636f",
        bg="white",
        justify="left",
        wraplength=260
    ).pack(anchor="w", pady=(10, 24))

    def launch_student_registration():
        root.destroy()
        student_register.open_student_registration()

    tk.Button(
        student_card,
        text="Open Registration",
        command=launch_student_registration,
        font=("Arial", 12, "bold"),
        bg="#2f5d50",
        fg="white",
        activebackground="#264b41",
        activeforeground="white",
        relief="flat",
        padx=16,
        pady=10,
        cursor="hand2"
    ).pack(anchor="w")

    footer = tk.Frame(root, bg="#f6f1e8")
    footer.pack(fill="x", padx=34, pady=(0, 24))

    tk.Label(
        footer,
        text="Run the project with python main.py",
        font=("Arial", 10, "italic"),
        fg="#6b645d",
        bg="#f6f1e8"
    ).pack(side="left")

    tk.Button(
        footer,
        text="Exit",
        command=root.destroy,
        width=12,
        font=("Arial", 11, "bold"),
        bg="#12324a",
        fg="white",
        activebackground="#0f273a",
        activeforeground="white",
        relief="flat",
        cursor="hand2"
    ).pack(side="right")

    root.mainloop()


if __name__ == "__main__":
    open_dashboard()
