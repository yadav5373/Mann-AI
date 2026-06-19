import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import os



engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Mann:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except:
        return ""

def wake_word_detected(text):
    return "mann" in text or "hey mann" in text

def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning! I am Mann.")
    elif hour < 18:
        speak("Good afternoon! I am Mann.")
    else:
        speak("Good evening! I am Mann.")

def chatbot_response(command):
    # Simple offline responses
    if "how are you" in command:
        return "I'm doing great. How can I help you?"
    elif "your name" in command:
        return "My name is Mann."
    elif "who made you" in command:
        return "I was created using Python."
    else:
        return None


def ai_response(prompt):
    try:
        import openai
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['choices'][0]['message']['content']
    except:
        return "I couldn't connect to AI service."

def process_command(command):
    
    if "time" in command:
        speak(datetime.datetime.now().strftime("%H:%M"))

    elif "date" in command:
        speak(datetime.datetime.now().strftime("%B %d, %Y"))

    
    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "open google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    
    elif "wikipedia" in command:
        speak("Searching Wikipedia")
        try:
            result = wikipedia.summary(command.replace("wikipedia", ""), sentences=2)
            speak(result)
        except:
            speak("Sorry, I couldn't find anything.")

    
    elif "open notepad" in command:
        os.system("notepad")
        speak("Opening Notepad")

    elif "open calculator" in command:
        os.system("calc")
        speak("Opening Calculator")

    
    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        exit()

    
    else:
        response = chatbot_response(command)
        if response:
            speak(response)
        else:
            
            speak("Let me think...")
            reply = ai_response(command)
            speak(reply)


if __name__ == "__main__":
    greet()
    speak("Say 'Hey Mann' to activate me.")

    while True:
        text = listen()

        if wake_word_detected(text):
            speak("Yes, I am listening.")
            command = listen()
            if command:
                process_command(command)
