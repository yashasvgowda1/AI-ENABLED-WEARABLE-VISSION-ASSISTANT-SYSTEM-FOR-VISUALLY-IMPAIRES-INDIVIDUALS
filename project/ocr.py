import easyocr
from config import OCR_LANGUAGES


class OCRReader:

    def __init__(self):
        print("Loading OCR Model...")
        self.reader = easyocr.Reader(OCR_LANGUAGES)
        print("OCR Model Loaded!")

    def read_text(self, frame):

        results = self.reader.readtext(frame)

        detected_text = []

        for result in results:

            text = result[1]
            confidence = result[2]

            detected_text.append({
                "text": text,
                "confidence": round(confidence, 2)
            })

        return detected_text