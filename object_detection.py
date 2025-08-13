from ultralytics import YOLO
import cv2

model = YOLO("assets/yolov8.pt")

def detect_objects(frame):
    results = model(frame)[0]
    labels = []
    for box in results.boxes:
        cls = int(box.cls[0])
        label = model.names[cls]
        labels.append(label)
    return list(set(labels))