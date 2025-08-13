import speech_recognition as sr

r = sr.Recognizer()

try:
    with sr.Microphone() as source:
        print("Mic is working. Speak something:")
        audio = r.listen(source)
        print("You said:", r.recognize_google(audio))
except Exception as e:
    print("Mic error:", e)
