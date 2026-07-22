import os
import pyautogui
from google import genai
from PIL import Image
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def take_screenshot():

    os.makedirs("screenshots", exist_ok=True)

    path = "screenshots/current.png"

    pyautogui.screenshot(path)

    return path

def analyze_image(image_path, prompt):

    SYSTEM_PROMPT = f"""
    You are Kushi, my personal desktop assistant.

    Rules:
    - Answer naturally.
    - Be concise.
    - Maximum 3-4 sentences.
    - If the user asks to describe the screen, summarize only the important things.
    - If they ask about an error, explain the cause and solution briefly.
    - If they ask to read text, read only the relevant text.
    - Do not use markdown.
    - Do not use bullet points unless requested.

    User request:
    {prompt}
    """

    try:
        image = Image.open(image_path)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                SYSTEM_PROMPT,
                image
            ]
        )

        return response.text

    except Exception as e:
        return f"Vision Error: {e}"

def analyze_screen(prompt):

    image = take_screenshot()

    answer = analyze_image(image, prompt)

    return answer