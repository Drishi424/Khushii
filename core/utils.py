import subprocess
import psutil
import pyautogui
import datetime
import os
import ctypes
import requests

def open_notepad():
    subprocess.Popen(["notepad.exe"])

def is_notepad_running():
    for process in psutil.process_iter(attrs=['name']):
        try:
            if process.info['name'] and process.info['name'].lower() == "notepad.exe":
                return True
        except:
            continue
    return False

def is_app_running(app_name):
    for process in psutil.process_iter(attrs=['name']):
        try:
            if process.info['name'] and app_name.lower() in process.info['name'].lower():
                return True
        except:
            continue
    return False

def type_in_notepad(text, delay=0.05):
    if not is_notepad_running():
        print("Opening Notepad...")
        open_notepad()
        # Reduced sleep for efficiency
        import time
        time.sleep(1)
    time.sleep(0.5)
    pyautogui.write(text, interval=delay)

def get_system_status():
    cpu_usage = psutil.cpu_percent(interval=0.5)  # Reduced interval
    memory_info = psutil.virtual_memory()
    battery_info = psutil.sensors_battery()
    status = {
        "cpu": cpu_usage,
        "memory": {
            "percent": memory_info.percent,
            "total": memory_info.total,
            "available": memory_info.available
        },
        "battery": {
            "percent": battery_info.percent if battery_info else "N/A",
            "plugged_in": battery_info.power_plugged if battery_info else "N/A"
        }
    }
    return status

def get_weather(city):
    api_key = os.getenv("weather_api")
    if not api_key:
        print("Weather API key not found.")
        return None
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url, timeout=5)
        return response.json()
    except:
        return None

def screen_lock():
    ctypes.windll.user32.LockWorkStation()

def take_screenshot():
    current_time = datetime.datetime.now()
    folder = "screenshots"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(
        folder,
        f"screenshot_{current_time.strftime('%Y%m%d_%H%M%S')}.png"
    )
    pyautogui.screenshot(path)
    print(f"Screenshot saved as {path}")
    return path