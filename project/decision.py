"""
decision.py
Decision Module
Combines object detection and OCR results into a natural sentence.
"""


class DecisionMaker:

    def create_message(self, objects, texts):

        message = ""

        # Object Detection
        if len(objects) > 0:

            names = []

            for obj in objects:
                names.append(obj["name"])

            names = list(set(names))

            message += "I can see "

            message += ", ".join(names)

            message += ". "

        else:

            message += "No objects detected. "

        # OCR
        if len(texts) > 0:

            message += "The text says "

            detected_text = []

            for txt in texts:
                detected_text.append(txt["text"])

            message += " ".join(detected_text)

        return message