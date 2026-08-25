"""
Configuration file for AI Wearable Vision Assistant
"""

# ==========================
# Camera Settings
# ==========================
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# ==========================
# YOLO Model Settings
# ==========================
MODEL_PATH = "models/yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.50

# ==========================
# OCR Settings
# ==========================
OCR_LANGUAGES = ['en']

# ==========================
# Speech Settings
# ==========================
USE_GTTS = False          # False = pyttsx3 (offline), True = gTTS
SPEECH_RATE = 160
SPEECH_VOLUME = 1.0

# ==========================
# Obstacle Detection
# ==========================
WARNING_DISTANCE_CM = 100

# ==========================
# Output Folder
# ==========================
OUTPUT_FOLDER = "output"