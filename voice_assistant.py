
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)

# Initialize speech recognizer
recognizer = sr.Recognizer()


# Function to speak
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# Function to listen to user

def listen():
    try:
        with sr.Microphone() as source:
            print("\nListening...")

            recognizer.adjust_for_ambient_noise(
                source, duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

            print("Recognizing...")

            command = recognizer.recognize_google(audio)
            print("You:", command)

            return command.lower()

    except sr.WaitTimeoutError:
        speak("I did not hear anything. Please try again.")

    except sr.UnknownValueError:
        speak("Sorry, I could not understand your voice.")

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")

    except OSError:
        speak("Microphone is not available.")

    return ""


# Function to process commands
def process_command(command):

    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you today?")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + current_date)

    elif "search" in command:
        query = command.replace("search", "", 1).strip()

        if query:
            speak("Searching the web for " + query)
            webbrowser.open(
                "https://www.google.com/search?q=" + query.replace(" ", "+")
            )
        else:
            speak("Please tell me what you want to search.")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "how are you" in command:
        speak("I am fine. Thank you for asking!")

    elif "your name" in command:
        speak("I am your Python voice assistant.")

    elif "stop" in command or "exit" in command or "goodbye" in command:
        speak("Goodbye! Have a nice day.")
        return False

    else:
        speak("Sorry, I don't know that command yet.")

    return True


# Main program
def main():

    print("====================================")
    print("         PYTHON VOICE ASSISTANT")
    print("====================================")

    speak("Hello! I am your voice assistant.")
    speak("How can I help you today?")
    speak("Say stop or exit to close me.")

    running = True

    while running:
        command = listen()

        if command:
            running = process_command(command)


# Start the assistant
if __name__ == "__main__":
    main()
