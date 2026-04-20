import cv2
import mysql.connector


faceCascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)


recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.read("trainer/trainer.yml")


def get_student_details(roll_no):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="face_attendance"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT name, roll_no
        FROM students
        WHERE roll_no = %s
        """,
        (str(roll_no),)
    )

    row = cursor.fetchone()

    conn.close()

    return row


cap = cv2.VideoCapture(0)


while True:

    ret, img = cap.read()

    if not ret:
        break


    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(gray, 1.3, 5)


    for (x, y, w, h) in faces:

        roll_no, confidence = recognizer.predict(
            gray[y:y+h, x:x+w]
        )


        if confidence < 70:

            student = get_student_details(roll_no)

            if student:

                student_name, roll_no = student

                name = f"{student_name} ({roll_no})"

            else:

                name = "Unknown"

        else:

            name = "Unknown"


        cv2.rectangle(img,
                      (x, y),
                      (x+w, y+h),
                      (0,255,0), 2)


        cv2.putText(img,
                    name,
                    (x, y-5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255,255,255),
                    2)


    cv2.imshow("Attendance System", img)


    if cv2.waitKey(1) == 13:
        break


cap.release()

cv2.destroyAllWindows()
