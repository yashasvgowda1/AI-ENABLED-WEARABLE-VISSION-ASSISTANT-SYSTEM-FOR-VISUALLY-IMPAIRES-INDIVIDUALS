"""
speech.py
Text-to-Speech Module
"""

import pyttsx3
from config import SPEECH_RATE, SPEECH_VOLUME


class Speaker:

    def __init__(self):
        self.engine = pyttsx3.init()

        self.engine.setProperty("rate", SPEECH_RATE)
        self.engine.setProperty("volume", SPEECH_VOLUME)

    def speak(self, message):

        print("Assistant:", message)

        self.engine.say(message)

        self.engine.runAndWait()