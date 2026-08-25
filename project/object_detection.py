from ultralytics import YOLO
import cv2
from config import MODEL_PATH, CONFIDENCE_THRESHOLD


class ObjectDetector:

    def __init__(self):
        print("Loading YOLOv8 model...")
        self.model = YOLO(MODEL_PATH)
        print("YOLOv8 Loaded Successfully!")

    def detect(self, frame):

        results = self.model(
            frame,
            conf=CONFIDENCE_THRESHOLD,
            verbose=False
        )

        annotated_frame = results[0].plot()

        detected_objects = []

        for box in results[0].boxes:

            cls_id = int(box.cls[0])

            class_name = self.model.names[cls_id]

            confidence = float(box.conf[0])

            detected_objects.append({
                "name": class_name,
                "confidence": round(confidence, 2)
            })

        return annotated_frame, detected_objects