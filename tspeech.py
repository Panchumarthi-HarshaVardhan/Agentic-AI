from gtts import gTTS

def text_to_speech(text, lang='en'):
    speech = gTTS(text, lang=lang, slow=False)
    speech.save("output.mp4")
#text = input("Enter text to convert to speech : ")
#text_to_speech(text)


from googletrans import Translator

def EtoT(text):
    translator = Translator()
    Translation = translator.translate(text, src='en', dest='te')
    te_text = Translation.text
    print(te_text)
    
    speech = gTTS(text, lang='en', slow=False)
    speech.save("output.wav")
    
text = input("Enter text to translate: ")
EtoT(text)