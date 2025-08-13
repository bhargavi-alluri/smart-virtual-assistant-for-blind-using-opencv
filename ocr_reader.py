# vision/ocr_reader.py

import cv2
import pytesseract

# ✅ Correct way to set the Tesseract path (use raw string `r""`)
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\win2s\OneDrive\Desktop\smart_vision_assistant\Tesseract-OCR\tesseract.exe"

def extract_text(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)  # Convert to grayscale
    text = pytesseract.image_to_string(gray)        # Extract text using Tesseract
    return text.strip()



