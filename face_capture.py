import cv2
import os
import time
import re
import mysql.connector


face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


def safe_text(value):
    return re.sub(r'[^a-zA-Z0-9_-]', '_', value.strip())


def face_cropped(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray, 1.3, 5)

    if len(faces) == 0:
        return None

    for (x, y, w, h) in faces:
        return img[y:y+h, x:x+w]


def capture_faces(roll_no, student_name):
    cap = None

    for i in range(3):
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)

        if cap.isOpened():
            print(f"Camera opened successfully at index {i}")
            break

    if cap is None or not cap.isOpened():
        print("ERROR: Camera not detected")
        return None

    time.sleep(2)

    if not cap.isOpened():
        print("Camera could not be opened.")
        return None

    img_id = 0
    dataset_path = "dataset"

    if not os.path.exists(dataset_path):
        os.makedirs(dataset_path)

    safe_roll = safe_text(roll_no)
    safe_name = safe_text(student_name)
    last_saved_file = None

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Frame not received.")
            continue

        cropped = face_cropped(frame)

        if cropped is not None:
            img_id += 1

            face = cv2.resize(cropped, (200, 200))
            face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

            file_path = f"{dataset_path}/{safe_roll}_{safe_name}_{img_id}.jpg"
            cv2.imwrite(file_path, face)
            last_saved_file = file_path

            cv2.putText(
                face,
                str(img_id),
                (50, 50),
                cv2.FONT_HERSHEY_COMPLEX,
                1,
                (255, 255, 255),
                2
            )

            cv2.imshow("Capturing Face", face)

        if cv2.waitKey(1) == 13 or img_id == 100:
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Face capture completed successfully!")
    return last_saved_file


def save_student_and_capture(roll_no, student_name):
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="face_attendance"
    )

    cursor = db.cursor()

    cursor.execute(
        """
        INSERT INTO students (roll_no, name)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE
            name = VALUES(name)
        """,
        (roll_no, student_name)
    )

    db.commit()

    saved_image_path = capture_faces(roll_no, student_name)

    if saved_image_path:
        cursor.execute(
            """
            UPDATE students
            SET face_image = %s
            WHERE roll_no = %s
            """,
            (saved_image_path, roll_no)
        )
        db.commit()

    db.close()
    return saved_image_path


if __name__ == "__main__":
    roll_no = input("Enter Roll No: ")
    student_name = input("Enter Student Name: ")

    try:
        saved_image_path = save_student_and_capture(
            roll_no,
            student_name
        )
        print("Student saved to database successfully")
        if saved_image_path:
            print("Face image path saved:", saved_image_path)

    except Exception as e:
        print("Database insert failed:", e)
