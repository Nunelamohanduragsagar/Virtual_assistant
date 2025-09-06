# import required modules
import os
import datetime
import pyttsx3
import speech_recognition as sr
import webbrowser

# create engine for text to speech
engine = pyttsx3.init()
engine.setProperty('rate', 175)

# Speak function
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()  # Corrected

# Command taking function
def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:  # Corrected
        print("Listening.......")
        audio = listener.listen(source)
        try:
            command = listener.recognize_google(audio)  # audio to text
            command = command.lower()  # Corrected
            print("You said:", command)
            return command
        except:
            return ""

# Create run assistant function
def run_assistant():
    command = take_command()
    
    if "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {time}")

    elif "date" in command:
        today = datetime.date.today()
        speak(f"Today's date is {today.strftime('%d %B %Y')}")  # formatted date

    elif "open notepad" in command:
        speak("Opening notepad")
        os.system('notepad')

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com/")

    elif "hey siri" in command:
        query = command.replace("hey siri", "").strip()
        if query:
            url = f"https://www.google.com/search?q={query}"
            speak(f"Looking for {query}")
            webbrowser.open(url)

    elif "bye" in command or "stop" in command:
        speak("Okay, bye bye!")
        exit()

    else:
        speak("I am here to assist you. Ask me things like 'open YouTube', 'open notepad', 'time' or 'date'.")

# main function
if __name__ == "__main__":
    speak("Hey buddy, hi! Today I am here to assist you in opening YouTube, notepad, or telling you the time or date.")
    while True:
        run_assistant()