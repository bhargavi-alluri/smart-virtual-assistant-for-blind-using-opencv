import cv2
import pytesseract
import numpy as np
import re

def preprocess_image(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    thresh = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 11, 2)
    return thresh

def normalize_text(text):
    text = text.upper()
    text = text.replace('O', '0')
    return re.sub(r'\D', '', text)

def detect_currency(frame):
    processed_frame = preprocess_image(frame)
    custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789'
    text = pytesseract.image_to_string(processed_frame, config=custom_config)
    norm_text = normalize_text(text)

    currency_map = {
        
  "1":    "₹1 Note (Government of India issue)",
  "5":    "₹5 Gandhi Series Note",
  "10_old": "₹10 Gandhi Series Note (Old)",
  "10":   "₹10 Gandhi New Series Note",
  "20_old": "₹20 Gandhi Series Note (Old)",
  "20":   "₹20 Gandhi New Series Note",
  "50_old": "₹50 Gandhi Series Note (Old)",
  "50":   "₹50 Gandhi New Series Note",
  "100_old":"₹100 Gandhi Series Note (Old)",
  "100":  "₹100 Gandhi New Series Note",
  "200":  "₹200 Gandhi New Series Note",
  "500_old":"₹500 Gandhi Series Note (Old)",
  "500":  "₹500 Gandhi New Series Note",
  "2000": "₹2000 Gandhi New Series Note"
}

    

    for value, label in currency_map.items():
        if value in norm_text:
            return label

    return "20 not e detected"

