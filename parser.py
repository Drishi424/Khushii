from config import WRITE_KEYWORDS

def parse_command(cmd):
    actions = []

    if " and " in cmd:
        for part in cmd.split(" and "):
            actions.extend(parse_command(part))
        return actions

    cmd = cmd.strip()

    if cmd.startswith("write ") and " in " in cmd:
        text, app = cmd.split(" in ", 1)
        message = text.replace("write ", "").strip()
        actions.append(("write", app.strip(), message))

    elif cmd.startswith("open "):
        app = cmd.replace("open ", "").strip()
        actions.append(("open", app, None))

    elif cmd.startswith("search "):
        query = cmd.replace("search ", "").strip()
        actions.append(("search", None, query))

    elif cmd == "date":
        actions.append(("date", None, None))

    elif cmd == "take screenshot":
        actions.append(("screenshot", None, None))

    elif cmd == "system status":
        actions.append(("system_status", None, None))
        
    elif cmd.startswith("weather in "):
        city = cmd.replace("weather in ", "").strip()
        actions.append(("weather", None, city))

    elif cmd.startswith("play "):
        song = cmd.replace("play ", "").strip()
        actions.append(("play", None, song))

    elif cmd == "pause":
        actions.append(("pause", None, None))

    elif cmd == "resume":
        actions.append(("resume", None, None))

    elif cmd == "next":
        actions.append(("next", None, None))

    elif cmd == "mute":
        actions.append(("mute", None, None))

    elif cmd == "help":
        actions.append(("help", None, None))

    elif cmd == "lock screen":
        actions.append(("lock_screen", None, None))

    elif cmd.startswith("save contact "):
        try:
            data = cmd.replace("save contact ", "", 1)
            name, number = data.rsplit(" ", 1)
            actions.append(("save_contact", None, (name.strip(), number.strip())))
        except:
            print("Use: save contact <name> <number>")

    elif cmd.startswith("send whatsapp message to "):
        try:
            data = cmd.replace("send whatsapp message to ", "", 1)
            contact, message = data.split(" saying ", 1)
            actions.append(("whatsapp", None, (contact.strip(), message.strip())))
        except:
            print("Use: send whatsapp message to <contact/number> saying <message>")

    elif "what is on my screen" in cmd:
        actions.append(("vision", None, "Describe everything visible on my screen."))

    elif "read this screen" in cmd:
        actions.append(("vision", None, "Read all the text on this screen."))

    elif "explain this error" in cmd:
        actions.append(("vision", None, "Explain the error shown on this screen."))
        
    return actions