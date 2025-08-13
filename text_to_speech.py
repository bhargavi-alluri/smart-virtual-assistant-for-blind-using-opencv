import pyttsx3

# Initialize the engine
engine = pyttsx3.init()

# Optional: List available voices
def list_voices():
    voices = engine.getProperty('voices')
    for index, voice in enumerate(voices):
        print(f"{index}: {voice.name} ({voice.languages})")

# Enhanced speak function with customization
def speak(text, rate=150, volume=1.0, voice_index=None):
    engine.setProperty('rate', rate)           # Speed of speech
    engine.setProperty('volume', volume)       # Volume (0.0 to 1.0)

    if voice_index is not None:
        voices = engine.getProperty('voices')
        if 0 <= voice_index < len(voices):
            engine.setProperty('voice', voices[voice_index].id)

    engine.say(text)
    engine.runAndWait()

# Example usage:
# speak("Hello! This is your smart vision assistant.", rate=130, voice_index=0)
# list_voices()  # Use this to find out which voice index you prefer
