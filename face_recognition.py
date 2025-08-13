from deepface import DeepFace
import cv2

def recognize_face(frame):
    try:
        result = DeepFace.find(frame, db_path="face_db", enforce_detection=False)
        if result and len(result[0]) > 0:
            return result[0].iloc[0]["identity"].split("/")[-1]
        return "Unknown person"
    except:
        return "No face detected"