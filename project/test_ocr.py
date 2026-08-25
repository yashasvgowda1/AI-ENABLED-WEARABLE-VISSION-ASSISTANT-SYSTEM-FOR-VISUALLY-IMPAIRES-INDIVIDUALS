from camera import Camera
from ocr import OCRReader
import cv2

camera = Camera()
ocr = OCRReader()

while True:

    frame = camera.get_frame()

    if frame is None:
        break

    texts = ocr.read_text(frame)

    for item in texts:
        print(item)

    cv2.imshow("OCR Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()