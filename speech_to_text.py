import speech_recognition as sr

def get_command():
    r = sr.Recognizer()

    # Optional: List all available microphones and pick one if needed
    # print(sr.Microphone.list_microphone_names())

    try:
        # Use a specific microphone if you know the index (optional)
        with sr.Microphone() as source:
            print("🎤 Adjusting for ambient noise...")
            r.adjust_for_ambient_noise(source, duration=1)  # More reliable calibration
            print("🎙️ Listening... Speak now.")
            audio = r.listen(source, timeout=10, phrase_time_limit=7)
            print("🔍 Recognizing...")
            command = r.recognize_google(audio)
            print(f"✅ Recognized: {command}")
            return command.lower()

    except sr.WaitTimeoutError:
        print("⏰ Listening timed out. No speech detected.")
    except sr.UnknownValueError:
        print("❌ Could not understand audio.")
    except sr.RequestError as e:
        print(f"🌐 Could not request results; {e}")
    except Exception as e:
        print(f"⚠️ Error: {e}")

    return ""
