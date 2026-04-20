import cv2
import numpy as np
from PIL import Image
import os

dataset_path = "dataset"


def get_images_and_labels(path):

    image_paths = [
        os.path.join(path, f)
        for f in os.listdir(path)
        if f.endswith(".jpg")
    ]

    face_samples = []
    ids = []

    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    for image_path in image_paths:

        pil_img = Image.open(image_path).convert("L")
        img_numpy = np.array(pil_img, "uint8")

        filename = os.path.split(image_path)[-1]

        # filename format:
        # studentID_name_imgNo.jpg

        student_id = filename.split("_")[0]

        try:
            student_id = int(student_id)
        except:
            continue

        faces = detector.detectMultiScale(img_numpy)

        for (x, y, w, h) in faces:
            face_samples.append(img_numpy[y:y+h, x:x+w])
            ids.append(student_id)

    return face_samples, ids


print("Training faces... please wait")

faces, ids = get_images_and_labels(dataset_path)

if len(faces) == 0:
    print("❌ No images found inside dataset folder")
    exit()

recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.train(faces, np.array(ids))

if not os.path.exists("trainer"):
    os.makedirs("trainer")

recognizer.save("trainer/trainer.yml")

print("✅ Training completed successfully")