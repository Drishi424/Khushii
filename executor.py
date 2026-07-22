import datetime
import pyautogui

from core.utils import get_system_status, get_weather, screen_lock, take_screenshot, open_notepad, is_notepad_running
from core.app_launcher import is_app_running, find_and_open_app
from core.browser_controls import web_search, youtube_play, pause_youtube, resume_youtube, next_youtube, mute_youtube
from core.voice import respond
from core.whatsapp import save_contact, whatsapp_message
from core.gemini import process_gemini_request, write_response, speak_response
from core.vision import analyze_screen
from config import WRITE_KEYWORDS

def execute_action(action, app, data):

    if action == "open":
        if app == "notepad":
            if not is_notepad_running():
                respond("Opening Notepad")
                open_notepad()
            else:
                respond("Notepad already running")
        else:
            if not is_app_running(app):
                respond(f"Opening {app}")
                find_and_open_app(app)
            else:
                respond(f"{app} already running")

    elif action == "write":
        if app == "notepad":
            from core.utils import type_in_notepad
            type_in_notepad(data)
            pyautogui.press('enter')
        else:
            print(f"Write not supported for {app}")

    elif action == "search":
        respond(f"Searching the web for {data}")
        web_search(data)

    elif action == "date":
        now = datetime.datetime.now()
        respond("Current date and time:")
        respond(now.strftime("%Y-%m-%d %H:%M:%S"))

    elif action == "screenshot":
        take_screenshot()
        respond("Screenshot taken and saved.")

    elif action == "system_status":
        status = get_system_status()
        print(f"CPU Usage: {status['cpu']}%")
        print(f"Memory Usage: {status['memory']['percent']}% (Available: {status['memory']['available'] / (1024**3):.2f} GB)")
        respond(f"CPU Usage is at {status['cpu']} percent. Memory usage is at {status['memory']['percent']} percent and battery is at {status['battery']['percent']} percent")

    elif action == "weather":
        city = data
        weather_info = get_weather(city)
        if weather_info and weather_info.get("cod") == 200:
            temp = weather_info["main"]["temp"]
            humidity = weather_info["main"]["humidity"]
            feels_like = weather_info["main"]["feels_like"]
            wind = weather_info["wind"]["speed"]
            desc = weather_info["weather"][0]["description"]
            respond(f"Weather in {city}: {temp}°C, {humidity}% humidity, {feels_like}°C feels like, {wind} m/s wind, {desc}")
        else:
            respond(f"Could not retrieve weather for {city}.")

    elif action == "play":
        youtube_play(data)
        respond(f"Playing {data} on YouTube")

    elif action == "pause":
        pause_youtube()
        print("Pausing YouTube video")

    elif action == "resume":
        resume_youtube()
        print("Resuming YouTube video")

    elif action == "next":
        next_youtube()
        print("Skipping to next YouTube video")

    elif action == "mute":
        mute_youtube()
        print("Toggling mute on YouTube video")

    elif action == "lock_screen":
        screen_lock()
        print("Locking the screen")

    elif action == "save_contact":
        name, number = data
        save_contact(name, number)
        respond(f"Saved contact {name}")

    elif action == "whatsapp":
        contact, message = data
        whatsapp_message(contact, message)
        respond(f"Sent WhatsApp message to {contact}")

    elif action == "gemini":

        mode, response = process_gemini_request(data)

        if mode == "write":
            write_response(response)
            respond("Done. I have written it in Notepad.")

        else:
            respond(response)

    elif action == "vision":
        answer = analyze_screen(data)
        respond(answer)

    elif action == "help":
        help_text = """
        Available Commands:
        - open <app>
        - write <text> in notepad
        - search <query>
        - date
        - take screenshot
        - system status
        - weather in <city>
        - play <song name>
        - pause / resume / next / mute
        - lock screen
        - save contact <name> <number>
        - send whatsapp message to <contact/number> saying <message>
        - exit
        """
        print(help_text)
        respond("I have listed the commands in the console.")