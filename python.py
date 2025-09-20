import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import sys
engine = pyttsx3.init()
def speak(text):
    """Converts text to speech."""
    engine.say(text)
    engine.runAndWait()
def listen():
    """Listens for a command and converts it to text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Listening...")
        recognizer.pause_threshold = 1
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio).lower()
            print(f"👉 You said: {command}")
            return command
        except sr.UnknownValueError:
            # This is not an error, just silence or unintelligible noise
            return ""
        except sr.RequestError:
            speak("Network error. Please check your internet connection.")
            return ""
def run_assistant():
    """Main loop for the voice assistant."""
    speak("Hello! I am your voice assistant. How can I help you?")

    while True:
        command = listen()

        if command in ["stop", "exit", "goodbye"]:
            speak("Goodbye!")
            sys.exit()

        elif "time" in command:
            # Use %I for 12-hour format with %p (AM/PM)
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {now}")

        elif "wikipedia" in command:
            speak("Searching Wikipedia...")
            # Use strip() to remove leading/trailing spaces
            query = command.replace("wikipedia", "").strip()
            try:
                result = wikipedia.summary(query, sentences=2)
                print(result)
                speak(result)
            except wikipedia.exceptions.PageError:
                speak(f"Sorry, I could not find a Wikipedia page for {query}.")
            except wikipedia.exceptions.DisambiguationError:
                speak(f"Sorry, {query} is ambiguous. Please be more specific.")

        elif "open youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "open google" in command or "open chrome" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        # Fallback for unrecognized commands that are not just silence
        elif command:
            speak("Sorry, I don't know how to do that yet.")


if __name__ == "__main__":
    run_assistant()




