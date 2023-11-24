import tkinter as tk
import time
import handler
import pyaudio
import win32com.client as wincl
import os
import speech_recognition as sr
import webbrowser
import datetime
import wikipedia
import pyjokes
import winsound
import json
from urllib.request import urlopen
import re
from bs4 import BeautifulSoup
import requests
import threading
import wolframalpha
import imdb
import pyttsx3
import pvporcupine
import struct
import subprocess
import dialogflow
from displayfunction import display
from google.cloud import dialogflow_v2beta1 as dialogflow
from google.api_core.exceptions import GoogleAPICallError
from pvporcupine import _porcupine
import os.path
import eel
import pygame
import pytz




USER = "Sir"
DIALOGFLOW_PROJECT_ID = 'pika-rmbw'
DIALOGFLOW_LANGUAGE_CODE = 'en'
SESSION_ID = 'me'
TALKING=False
SHOW=False


os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\Anubhav Khetan\Downloads\pika-rmbw-1081a278fbeb.json"

session_id = str(int(time.time()))


def speak(text):
    speak = wincl.Dispatch("SAPI.SpVoice")
   
    print("P.I.K.A.:"+text+"\n")
    speak.Speak(text)
    


def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        # Adjust for ambient noise and use a dynamic energy threshold
        r.adjust_for_ambient_noise(source)
        r.dynamic_energy_threshold = True

        print("Listening...")

        while True:
            try:
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
                query = r.recognize_google(audio, language="en-in")
                print(f"User said: {query}")
                return query.lower()
            except sr.WaitTimeoutError:
                print("Listening timed out. No speech detected.")
            except sr.UnknownValueError:
                print("Sorry, I could not understand your audio.")
            except Exception as e:
                print(f"An error occurred: {e}")











def search_google(query):
    try:
        url = f"https://www.google.com/search?q={query}"

        # Set a user agent to mimic a standard web browser
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36"
        }

        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        results = soup.find_all("div", class_="g")

        if results:
            for i in range(min(3, len(results))):  # Display the top 3 search results
                result = results[i]
                link = result.a["href"]
                title = result.h3.get_text()
                speak("Searching results on Google.")
                speak(f"Result {i + 1}: {title}")
                print(f"Result {i + 1}: {title}\n{link}\n")

    except Exception as e:
        print(f"An error occurred while searching Google: {e}")
        speak("I encountered an error while searching Google.")


def shut_down():
    os.system("shutdown /s /t 1")


def restart():
    os.system("shutdown /r /t 1")


def sleep_computer():
    speak("Putting the computer to sleep.")
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")




def DF(text_to_be_analyzed):
    # Create a session client
    session_client = dialogflow.SessionsClient()

    # Set your Dialogflow project and session ID
    project_id = 'pika-rmbw'  # Replace with your Dialogflow project ID
    session_id = 'session_id'  # Provide a unique session ID
    session = session_client.session_path(project_id, session_id)

    # Define the text input and query input
    text_input = dialogflow.types.TextInput(text=text_to_be_analyzed, language_code='en')
    query_input = dialogflow.types.QueryInput(text=text_input)

    try:
        # Send the query to Dialogflow
        response = session_client.detect_intent(session=session, query_input=query_input)
        print("Query text:", response.query_result.query_text)
        Pika_do = response.query_result.intent.display_name
        print("| Detected intent is:", Pika_do, "| Detected intent confidence:",
              response.query_result.intent_detection_confidence, end="| ")
        answer = response.query_result.fulfillment_text
    except GoogleAPICallError as e:
        print("Google API Call Error: " + str(e))
        answer = 'nu'
        Pika_do = 'error'
    except Exception as e:
        print("Exception: " + str(e))
        answer = 'nu'
        Pika_do = 'error'

    if answer != 'nu':
        # Assuming you have a function named 'speak' to speak the response
        speak(answer)

    return Pika_do


def ConversationFlow():
    speak("Welcome! How can I assist you today?")
    print("Listening....")
    while True:
        query = takecommand().lower()
        do_now = DF(query)

        if 'exit' in query:
            break

        if "the time" in query:
            strfTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"the time is {strfTime}")
            break

        elif 'hello' in query:
            speak("Hello! How can I help you?")

        if 'the date' in query:
            current_date = datetime.datetime.now().strftime("%Y-%m-%d")  # Format the date as YYYY-MM-DD
            speak(f"Today's date is {current_date}")
            break

        
        if 'the weather' in query:
            city = "Chennai"  # Replace with the desired city name
            api_key = "35de8ec1bf6aaca4b40fed0fe5118a85"  
            weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

            try:
                response = requests.get(weather_url)
                data = response.json()

                if response.status_code == 200:
                    description = data['weather'][0]['description']
                    temperature = data['main']['temp']
                    speak(f"The weather in {city} is {description} with a temperature of {temperature} degrees Celsius.")
                else:
                    speak("Sorry, I couldn't fetch the weather information at the moment.")
            except Exception as e:
                print(f"An error occurred while fetching weather data: {e}")
                speak("Sorry, I encountered an error while fetching the weather information.")
            break

        if 'wikipedia' in query:
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=3)
            speak("According to Wikipedia")
            print(results)
            speak(results)
            break

        if 'open youtube' in query:
            webbrowser.open("youtube.com")
            break

        if 'open google' in query:
            webbrowser.open("google.com")
            break

        if "shut down" in query:
            shut_down()
            break

        if "restart" in query:
            restart()
            break

        if "sleep" in query:
            sleep_computer()
            break

        if 'open stack overflow' in query:
            webbrowser.open("stackoverflow.com")
            break

        if 'open Notepad' in query:
            speak("Opening Notepad for you.")
            os.system("notepad.exe")
            break

        elif 'how are you' in query:
            speak("I am fine, Thank you")
            speak("How are you, Sir")

        elif 'fine' in query or "good" in query:
            speak("It's good to know that your fine")

        elif 'joke' in query:
            speak(pyjokes.get_joke())

        if 'search' in query or 'play' in query:

            query = query.replace("search", "")
            query = query.replace("play", "")
            webbrowser.open(query)
            break

        elif 'powerpoint presentation' in query:
            speak("opening Power Point presentation")
            power = r"C:\Users\Anubhav Khetan\Desktop\MINI PROJECT.pptx"
            os.startfile(power)
            break

        if 'play music' in query:
            speak("Playing music for you.")
            os.system("spotify.exe")
            break


time.sleep(2)


def main():
    _porcupine = None
    pa = None
    audio_stream = None

    print("P.I.K.A. version 1.2 - Online and Ready!")
    print('**************************************************************')
    print("P.I.K.A.: Awaiting your call " + USER)

    try:
        access_key="t29ZARY2kexHbZIwedVD2Dgp5ZNtiliIK/OIOU/+vvpHIbXcWFiKQg=="
        _porcupine = pvporcupine.create(access_key="t29ZARY2kexHbZIwedVD2Dgp5ZNtiliIK/OIOU/+vvpHIbXcWFiKQg==",keywords=["computer"])
        pa = pyaudio.PyAudio()
        audio_stream = pa.open(
            rate=_porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,  # Corrected the typo here
            input=True,
            frames_per_buffer=_porcupine.frame_length
        )

        while True:
            pcm = audio_stream.read(_porcupine.frame_length)
            pcm = struct.unpack("h" * _porcupine.frame_length, pcm)

            keyword_index = _porcupine.process(pcm)
            if keyword_index >= 0:
                print("Hotword Detected.. ", end="")
                ConversationFlow()
                time.sleep(1)
                print("P.I.K.A.: Awaiting your call " + USER)

    finally:
        if _porcupine is not None:
            _porcupine.delete()
        if audio_stream is not None:
            audio_stream.close()
        if pa is not None:
            pa.terminate()

def eel():
  eel.init("www")
  os.system('start msedge.exe --app="http://127.0.0.1:5500/www/index.html"')
  eel.start('index.html',mode=None, host='localhost', block=True)

os.system('start msedge.exe --app="http://127.0.0.1:5500/www/index.html"')

"""# Create a Tkinter GUI window
root = tk.Tk()
root.title("Voice Assistant")

# Function to trigger the voice assistant's functionality
def assistant_action():
    main()

# Create a button to start the assistant
start_button = tk.Button(root, text="Start Voice Assistant", command=assistant_action)
start_button.pack()

# Create a text area for the assistant's responses
response_text = tk.Text(root, height=10, width=40)
response_text.pack()

# Function to display responses in the text area
def display_response(response):
    response_text.insert(tk.END, response + "\n")

root.mainloop()"""

if __name__ == "__main__":
    main()
