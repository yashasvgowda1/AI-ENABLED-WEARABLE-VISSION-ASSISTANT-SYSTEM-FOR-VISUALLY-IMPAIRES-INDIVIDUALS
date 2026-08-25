"""
main.py
AI Wearable Vision Assistant
"""

import cv2

from camera import Camera
from object_detection import ObjectDetector
from ocr import OCRReader
from speech import Speaker
from decision import DecisionMaker


def main():

    camera = Camera()
    detector = ObjectDetector()
    ocr = OCRReader()
    speaker = Speaker()
    brain = DecisionMaker()

    last_message = ""

    while True:

        frame = camera.get_frame()

        if frame is None:
            break

        # Object Detection
        output_frame, objects = detector.detect(frame)

        # OCR
        texts = ocr.read_text(frame)

        # AI Decision
        message = brain.create_message(objects, texts)

        # Speak only if message changes
        if message != last_message:
            speaker.speak(message)
            last_message = message

        cv2.imshow("AI Vision Assistant", output_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()


if __name__ == "__main__":
    main()