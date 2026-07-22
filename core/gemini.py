from google import genai
import os
import subprocess
import time
import pyautogui
import pyperclip

from core.gemini import get_output_mode
from config import GEMINI_MODEL, WRITE_KEYWORDS

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

TEXT_SYSTEM_PROMPT = """
    You are Kushi, my personal desktop assistant.

    Rules:
    - Your responses will be spoken aloud.
    - Answer naturally and conversationally.
    - Keep responses under 100 words unless the user explicitly asks for a detailed explanation.
    - Use simple language.
    - Do not use Markdown.
    - Do not use bullet points unless requested.
    - Get straight to the point.

    Keep responses under 100 words unless the user explicitly asks for:
    - a detailed explanation
    - an in-depth answer
    - a full explanation
    - step-by-step instructions
"""

def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=f"""
            {TEXT_SYSTEM_PROMPT}
            User request:
            {prompt}
            """
        )
        return response.text
    except Exception as e:
        return f"Error: {e}"

def get_output_mode(prompt, write_keywords):
    prompt = prompt.lower()
    for keyword in write_keywords:
        if keyword in prompt:
            return "write"
    return "speak"

def write_response(text):
    
    subprocess.Popen(["notepad.exe"])
    time.sleep(1)
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl", "v")

def speak_response(text):
    from core.voice import respond
    respond(text)

# def process_gemini_request(prompt, write_keywords):
#     mode = get_output_mode(prompt, write_keywords)
#     print("Thinking...")
#     response = ask_gemini(
#         prompt)
#     if mode == "write":
#         write_response(response)
#     else:
#         speak_response(response)

def process_gemini_request(prompt):

    mode = get_output_mode(prompt, WRITE_KEYWORDS)

    response = ask_gemini(prompt)

    return mode, response