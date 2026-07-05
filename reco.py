import speech_recognition as sr 
from tkinter import messagebox

r = sr.Recognizer()

try:
    with sr.Microphone() as source:
        audio = r.listen(source)

        text = r.recognize_google(audio,)

        messagebox.showinfo(title="شما گفتید", message=text)
except sr.UnknownValueError:
        print("sorry please try again")

except ConnectionError:
    print("please check your internet and try again")