import asyncio
import edge_tts
import pygame
import os
import speech_recognition as sr
import winsound
import time

pygame.mixer.init()

async def generate_voice(text):
    communicate = edge_tts.Communicate(
        text,
        voice="en-US-JennyNeural"
    )
    await communicate.save("temp_voice.mp3")

def speak(text):
    try:
        asyncio.run(generate_voice(text))
        pygame.mixer.music.load("temp_voice.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        pygame.mixer.music.unload()
        if os.path.exists("temp_voice.mp3"):
            os.remove("temp_voice.mp3")
    except Exception as e:
        print(f"TTS Error: {e}")

def respond(text):
    print(text)
    speak(text)

def wake_ack():
    winsound.Beep(1000, 300)

def listen():
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300
    recognizer.dynamic_energy_threshold = True
    recognizer.pause_threshold = 0.8
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""
    except Exception as e:
        print("Error:", e)
        return ""

def wait_for_wake_word(wake_words):
    while True:
        text = listen()
        print("Wake heard:", text)
        if not text:
            continue
        if any(wake_word in text for wake_word in wake_words):
            wake_ack()
            return

def listen_for_command():
    cmd = listen()
    if not cmd:
        respond("I didn't catch that.")
        return None
    return cmd