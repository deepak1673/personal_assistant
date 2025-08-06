import streamlit as st
import speech_recognition as sr
import pyttsx3
import os
import threading
import time

from gemini import get_command_from_gemini
from actions import handle_command

def speak_text(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1)
    engine.say(text)
    engine.runAndWait()

def get_speech_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎙️ Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            st.success("✅ Got audio input")
            return recognizer.recognize_google(audio)
        except sr.WaitTimeoutError:
            return "Timeout"
        except sr.UnknownValueError:
            return "Could not understand"
        except sr.RequestError:
            return "API unavailable"

# --- Streamlit UI ---
st.set_page_config(page_title="AI Voice Assistant", layout="centered")
st.title("🧠 Personal Voice Assistant")
st.markdown("Click below and speak your command.")

# initialize history
if "history" not in st.session_state:
    st.session_state.history = []

# button to start listening
if st.button("🎙️ Speak Now"):
    text = get_speech_input()
    st.markdown(f"**🗣️ You said:** `{text}`")

    if text.lower() in ["timeout", "could not understand", "api unavailable"]:
        st.warning("Could not process your voice.")
    else:
        # first check local command handling
        response = handle_command(text)
        if response:
            threading.Thread(target=speak_text, args=(response,)).start()
            st.success(f"✅ Assistant: {response}")
            st.session_state.history.append(("You", text))
            st.session_state.history.append(("Assistant", response))
        else:
            # fallback to Gemini LLM
            command = get_command_from_gemini(text)
            if command == "GEMINI_QUOTA_EXCEEDED":
                st.error("❌ Gemini quota exceeded or unavailable.")
                st.session_state.history.append(("Assistant", "Gemini is currently unavailable."))
            elif command.startswith("start") or command.startswith("explorer"):
                os.system(command)
                reply = "Done. Command executed."
                threading.Thread(target=speak_text, args=(reply,)).start()
                st.success(f"✅ Assistant: {reply}")
                st.session_state.history.append(("Assistant", reply))
            else:
                threading.Thread(target=speak_text, args=(command,)).start()
                st.success(f"🧠 Assistant: {command}")
                st.session_state.history.append(("Assistant", command))

        time.sleep(1)

# show chat history
st.divider()
st.markdown("### 📝 Conversation History")
for speaker, msg in st.session_state.history:
    st.markdown(f"**{speaker}:** {msg}")
