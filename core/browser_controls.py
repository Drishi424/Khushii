import pyautogui
import time
from core.app_launcher import is_app_running, find_and_open_app
import pygetwindow as gw

def focus_chrome():
    windows = gw.getWindowsWithTitle("Chrome")
    if not windows:
        windows = gw.getWindowsWithTitle("Google Chrome")
    if windows:
        try:
            win = windows[0]
            if win.isMinimized:
                win.restore()
            win.activate()
            time.sleep(0.5)  # Reduced
            return True
        except:
            return False
    return False

def focus_brave():
    windows = gw.getWindowsWithTitle("Brave")
    if not windows:
        return False
    try:
        win = windows[0]
        if win.isMinimized:
            win.restore()
        win.activate()
        time.sleep(0.3)  # Reduced
        return True
    except Exception as e:
        print("Could not focus Brave:", e)
        return False

def web_search(query):
    if not is_app_running("chrome"):
        print("Opening Chrome...")
        find_and_open_app("chrome")
        time.sleep(1.5)
    if not focus_chrome():
        time.sleep(0.5)
        focus_chrome()
    time.sleep(0.3)
    pyautogui.write(query, interval=0.03)
    pyautogui.press('enter')

def youtube_play(query):
    if not is_app_running("brave"):
        find_and_open_app("brave")
        time.sleep(1.5)
    if focus_brave():
        pyautogui.hotkey("ctrl", "l")
        pyautogui.write(f"https://www.youtube.com/results?search_query={query}", interval=0.05)
        pyautogui.press("enter")
        time.sleep(2.5)
        pyautogui.press("tab", presses=50)  # Reduced presses for efficiency, may need tuning
        pyautogui.press("enter")

def pause_youtube():
    focus_brave()
    pyautogui.press('k')

def resume_youtube():
    focus_brave()
    pyautogui.press('k')

def next_youtube():
    focus_brave()
    pyautogui.hotkey('shift', 'n')

def mute_youtube():
    focus_brave()
    pyautogui.press('m')