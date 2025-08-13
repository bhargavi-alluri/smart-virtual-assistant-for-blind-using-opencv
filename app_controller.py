import pyautogui
import time

def type_text(text):
    time.sleep(1)
    pyautogui.typewrite(text, interval=0.05)

def save_file(filename="output.txt"):
    pyautogui.hotkey('ctrl', 's')
    time.sleep(1)
    pyautogui.typewrite(filename)
    pyautogui.press('enter')

def perform_calculation(expression):
    time.sleep(1)
    pyautogui.typewrite(expression)
    pyautogui.press('enter')

def close_active_window():
    pyautogui.hotkey('alt', 'f4')
