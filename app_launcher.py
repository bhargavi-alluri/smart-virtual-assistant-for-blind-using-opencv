import subprocess
import time

def launch(app_name):
    app_name = app_name.lower()

    # Notepad
    if "notepad" in app_name:
        subprocess.Popen(["notepad.exe"])
        time.sleep(2)  # Give time for Notepad to open

    # Calculator
    elif "calculator" in app_name or "calc" in app_name:
        subprocess.Popen(["calc.exe"])

    # Magnifier (for low vision users)
    elif "magnifier" in app_name:
        subprocess.Popen("magnify.exe")

    # Narrator (screen reader)
    elif "narrator" in app_name:
        subprocess.Popen("Narrator.exe")

    # Command Prompt
    elif "command prompt" in app_name or "cmd" in app_name:
        subprocess.Popen("cmd.exe")

    # File Explorer
    elif "explorer" in app_name or "file manager" in app_name:
        subprocess.Popen("explorer.exe")

    # WordPad
    elif "wordpad" in app_name:
        subprocess.Popen(["write.exe"])

    # Settings
    elif "settings" in app_name:
        subprocess.Popen("start ms-settings:", shell=True)

    # Control Panel
    elif "control panel" in app_name:
        subprocess.Popen("control.exe")

    # Paint
    elif "paint" in app_name:
        subprocess.Popen("mspaint.exe")

    # Microsoft Edge Browser
    elif "browser" in app_name or "edge" in app_name:
        subprocess.Popen("start msedge", shell=True)

    # Task Manager
    elif "task manager" in app_name:
        subprocess.Popen("taskmgr.exe")

    else:
        # Try launching generic app names (e.g., chrome, vscode, etc.)
        try:
            subprocess.Popen(app_name, shell=True)
        except Exception as e:
            print(f"Error: Could not open {app_name} - {e}")
