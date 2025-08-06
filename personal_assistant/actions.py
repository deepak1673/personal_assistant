import os
import webbrowser

def handle_command(text):
    text = text.lower()

    if "open chrome" in text:
        os.system("start chrome")
        return "Opening Chrome."

    elif "open youtube" in text:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube."

    elif "open vs code" in text:
        os.system("code")
        return "Opening Visual Studio Code."

    elif "show downloads" in text:
        os.system("start %USERPROFILE%\\Downloads")
        return "Opening Downloads folder."

    elif "shutdown" in text:
        os.system("shutdown /s /t 1")
        return "Shutting down the system."

    elif "restart" in text:
        os.system("shutdown /r /t 1")
        return "Restarting the system."

    elif "open cmd" in text or "open command prompt" in text:
        os.system("start cmd")
        return "Opening Command Prompt."

    return None
