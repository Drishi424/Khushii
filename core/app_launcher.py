import os
import time
import psutil

def find_and_open_app(app_name):
    paths = [
        "C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs",
        os.path.expandvars(r"%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs")
    ]

    app_name = app_name.lower()

    for path in paths:
        for root, dirs, files in os.walk(path):
            for file in files:
                if file.lower().endswith(".lnk") and app_name in file.lower():
                    os.startfile(os.path.join(root, file))
                    print(f"Opening {file}")
                    return True

    print("App not found.")
    return False

def is_app_running(app_name):

    for proc in psutil.process_iter(['name']):
        if proc.info['name'] and app_name.lower() in proc.info['name'].lower():
            return True
    return False