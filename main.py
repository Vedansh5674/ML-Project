# import speech_recognition as sr
# import pyttsx3
# import pywhatkit
# import datetime
# import wikipedia
# import pyjokes
#
# listener = sr.Recognizer()
#
# engine = pyttsx3.init()
# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[1].id)
#
#
# # Speak function
# def talk(text):
#     engine.say(text)
#     engine.runAndWait()
#
#
# # Take voice command
# def take_command():
#     command = ""
#     try:
#         with sr.Microphone() as source:
#             print("Listening...")
#             voice = listener.listen(source)
#             command = listener.recognize_google(voice)
#             command = command.lower()
#
#             if 'alexa' in command:
#                 command = command.replace('alexa', '')
#                 print(command)
#
#     except:
#         pass
#
#     return command
#
#
# # Main assistant logic
# def run_alexa():
#     command = take_command()
#     print(command)
#
#     if 'play' in command:
#         song = command.replace('play', '')
#         talk('Playing ' + song)
#         pywhatkit.playonyt(song)
#
#     elif 'time' in command:
#         time = datetime.datetime.now().strftime("%I:%M %p")
#         print(time)
#         talk('Current time is ' + time)
#
#     elif 'who the heck is' in command:
#         person = command.replace('who the heck is', '')
#         info = wikipedia.summary(person, 2)
#         print(info)
#         talk(info)
#
#     elif 'date' in command:
#         talk('Sorry, I have a headache')
#
#     elif 'are you single' in command:
#         talk('I am in a relationship with you')
#
#     elif 'joke' in command:
#         talk(pyjokes.get_joke())
#
#     else:
#         talk('Please say something again')
#
#
# # Run assistant
# while True:
#     run_alexa()



import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import webbrowser
import os

listener = sr.Recognizer()

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


# Speak Function
def talk(text):
    print(text)
    engine.say(text)
    engine.runAndWait()


# Listen Command
def take_command():
    command = ""
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()

            if 'alexa' in command:
                command = command.replace('alexa', '')

    except:
        pass

    return command


# Main Function
def run_alexa():
    command = take_command()
    print("Command:", command)

    # Play Song
    if 'play' in command:
        song = command.replace('play', '')
        talk('Playing ' + song)
        pywhatkit.playonyt(song)

    # Time
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk('Current time is ' + time)

    # Date
    elif 'date' in command:
        date = datetime.datetime.now().strftime('%d %B %Y')
        talk('Today is ' + date)

    # Wikipedia Search
    elif 'who is' in command:
        person = command.replace('who is', '')
        info = wikipedia.summary(person, 2)
        talk(info)

    # Google Search
    elif 'search' in command:
        search = command.replace('search', '')
        talk("Searching Google for " + search)
        pywhatkit.search(search)

    # Open YouTube
    elif 'open youtube' in command:
        talk("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    # Open Google
    elif 'open google' in command:
        talk("Opening Google")
        webbrowser.open("https://www.google.com")

    # Open StackOverflow
    elif 'open stackoverflow' in command:
        talk("Opening StackOverflow")
        webbrowser.open("https://stackoverflow.com")

    # Tell Joke
    elif 'joke' in command:
        talk(pyjokes.get_joke())

    # Open Chrome
    elif 'open chrome' in command:
        talk("Opening Chrome")
        os.system("start chrome")

    # Shutdown Computer
    elif 'shutdown' in command:
        talk("Shutting down the system")
        os.system("shutdown /s /t 5")

    # Restart Computer
    elif 'restart' in command:
        talk("Restarting the system")
        os.system("shutdown /r /t 5")

    # WhatsApp Message
    elif 'send message' in command:
        talk("Who should I send the message to?")
        number = input("Enter phone number with country code: ")
        talk("What is the message?")
        message = input("Enter message: ")

        hour = datetime.datetime.now().hour
        minute = datetime.datetime.now().minute + 2

        pywhatkit.sendwhatmsg(number, message, hour, minute)
        talk("Message sent")

    # Exit
    elif 'stop' in command or 'bye' in command:
        talk("Goodbye Vedansh")
        exit()

    else:
        talk("Please say the command again")


# Run Assistant
while True:
    run_alexa()
