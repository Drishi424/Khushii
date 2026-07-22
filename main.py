from core.voice import wait_for_wake_word, listen_for_command, respond
from parser import parse_command
from executor import execute_action
from config import WAKE_WORDS, WRITE_KEYWORDS
from core.gemini import process_gemini_request
import os

if __name__ == "__main__":
    respond("Hello Drishi! I am Khushi your personal desktop assistant. How can I help you today?")
    print("Say 'help' to see all commands.")
    while True:
        wait_for_wake_word(WAKE_WORDS)
        cmd = listen_for_command()
        if not cmd:
            continue
        if cmd == "exit":
            respond("Exiting assistant. Have a great day!")
            break
        actions = parse_command(cmd)
        if not actions:
            process_gemini_request(cmd, WRITE_KEYWORDS)
            continue
        for action, app, data in actions:
            execute_action(action, app, data)