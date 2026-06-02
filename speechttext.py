# pip3 install SpeechRecognition

import speech_recognition as sr
from pydub import AudioSegment

def stotext():
    recogninzer = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("Speak something... ")
        audio = recogninzer.listen(source)
    try:
        text = recogninzer.recognize_google(audio)
        print("You said " + text)
        return text
    
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio")
    except sr.RequestError:
        print("Could not load the results //")

# stotext()

def audiototext(audio_file):
    audio_file = "output.wav"
    recognizer = sr.Recognizer()
    
    with sr.AudioFile as source:
        audio = recognizer.record(source)
