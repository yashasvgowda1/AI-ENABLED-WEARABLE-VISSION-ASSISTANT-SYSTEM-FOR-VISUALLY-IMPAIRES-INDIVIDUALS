from camera import Camera
from object_detection import ObjectDetector
import cv2

camera = Camera()
detector = ObjectDetector()

while True:

    frame = camera.get_frame()

    if frame is None:
        break

    output, objects = detector.detect(frame)

    cv2.imshow("YOLOv8 Detection", output)

    print(objects)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()