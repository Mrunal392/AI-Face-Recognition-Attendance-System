import cv2
import mysql.connector
from datetime import datetime
import os
import time


def start_camera():

    for i in range(3):

        cap = cv2.VideoCapture(i)

        if cap.isOpened():
            print("✅ Camera opened at index", i)
            return cap

    print("❌ Camera not detected")
    return None


def recognize_face(subject):

    print("🎯 Face recognition started for:", subject)

    try:

        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="face_attendance"
        )

        cursor = db.cursor()

        print("✅ Database connected")

    except Exception as e:

        print("❌ Database connection failed:", e)
        return


    model_path = "trainer/trainer.yml"

    if not os.path.exists(model_path):

        print("❌ trainer.yml missing. Run trainer.py first.")
        return


    recognizer = cv2.face.LBPHFaceRecognizer_create()

    recognizer.read(model_path)


    faceCascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )


    cap = start_camera()

    if cap is None:
        return


    time.sleep(2)

    recognized_students = set()


    while True:

        ret, img = cap.read()

        if not ret:
            continue


        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        faces = faceCascade.detectMultiScale(gray, 1.3, 5)


        for (x, y, w, h) in faces:

            roll_no, confidence = recognizer.predict(
                gray[y:y+h, x:x+w]
            )


            if confidence < 70:

                cursor.execute(
                    """
                    SELECT name, roll_no
                    FROM students
                    WHERE roll_no = %s
                    """,
                    (str(roll_no),)
                )

                result = cursor.fetchone()


                if result:

                    student_name, roll_no = result

                    display_text = f"{student_name} - {roll_no}"


                    if roll_no not in recognized_students:

                        recognized_students.add(roll_no)

                        print("✅ Attendance marked for",
                              student_name)

                        now = datetime.now()

                        cursor.execute(
                            """
                            INSERT INTO attendance
                            (student_name,
                             subject_name,
                             attendance_date,
                             attendance_time,
                             status)
                            VALUES (%s,%s,%s,%s,%s)
                            """,
                            (
                                student_name,
                                subject,
                                now.date(),
                                now.time(),
                                "Present"
                            )
                        )

                        db.commit()

                else:

                    display_text = "Unknown"


            else:

                display_text = "Unknown"


            cv2.rectangle(
                img,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )


            cv2.putText(
                img,
                display_text,
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )


        cv2.imshow(
            "Face Recognition Attendance",
            img
        )


        if cv2.waitKey(1) == 13:
            break


    cap.release()

    cv2.destroyAllWindows()

    db.close()

    print("📁 Attendance session finished")
