import cv2
import pytesseract

from vision.object_detection import detect_objects
from vision.ocr_reader import extract_text
from vision.currency_detector import detect_currency
from voice.speech_to_text import get_command
from voice.text_to_speech import speak
from system.app_launcher import launch
from system.app_controller import type_text, save_file, perform_calculation, close_active_window


pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

cap = cv2.VideoCapture(0)
speak("VisionaryAid is ready")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    speak("Listening for command")
    command = get_command()
    if not command:
        continue

    command = command.lower()

    if "object" in command:
        objects = detect_objects(frame)
        speak("I see: " + ", ".join(objects) if objects else "No objects detected.")

    elif "read" in command or "text" in command:
        text = extract_text(frame)
        speak(text if text else "No text found.")

    elif "currency" in command:
        money = detect_currency(frame)
        speak(f"Detected: {money}" if money else "No currency detected.")

    elif "open" in command:
        app = command.replace("open", "").strip()
        launch(app)
        speak(f"Opening {app}")

    elif "write" in command:
        text = command.replace("write", "").strip()
        type_text(text)
        speak("Text written")

    elif "save as" in command:
        speak("Please say the filename to save")
        filename = get_command()
        if filename:
            filename = filename.strip().replace(" ", "_") + ".txt"
            save_file(filename)
            speak(f"File saved as {filename}")
        else:
            speak("Filename not recognized")

    elif "save" in command:
        save_file()
        speak("File saved")

    elif "calculate" in command:
        expression = command.replace("calculate", "").strip()
        perform_calculation(expression)
        speak("Calculation performed")

    elif "close" in command:
        close_active_window()
        speak("Window closed")

    elif "exit" in command or "quit" in command:
        speak("Goodbye.")
        break

cap.release()
cv2.destroyAllWindows()
