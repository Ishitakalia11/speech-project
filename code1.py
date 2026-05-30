import speech_recognition as sr
import pyttsx3 # <-- NEW IMPORT for Text-to-Speech
import os
import sys

# Initialize the TTS engine once globally
try:
    engine = pyttsx3.init()
    # Optional: Set a faster speaking rate
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate - 30) # Speak slightly slower
    
except Exception as e:
    # Handle case where TTS engine might not initialize (less common)
    print(f"Warning: Text-to-Speech engine failed to initialize: {e}. Responses will be text-only.")
    engine = None


def speak(text):
    """
    Converts text to speech and plays it out loud.
    If the engine is not initialized, it falls back to print.
    """
    print(f"Assistant: {text}") # Print the assistant's reply for the console log
    if engine:
        engine.say(text)
        engine.runAndWait()


def listen_and_transcribe():
    """
    Listens to the microphone, detects speech, and prints/speaks the transcribed text.
    """
    # 1. Initialize the Recognizer
    r = sr.Recognizer()
    
    # Optional: Adjust for ambient noise once before listening
    welcome_message = "Initializing voice assistant. Please wait a moment."
    speak(welcome_message)
    
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1.5)
        
    ready_message = "Adjustment complete. I am now listening for commands."
    speak(ready_message)
    print("-" * 30)

    while True:
        # 2. Use the default microphone as the audio source
        with sr.Microphone() as source:
            print("Listening... Speak now.")
            
            try:
                audio = r.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                print("No speech detected within the timeout. Retrying...")
                continue # Go back to the start of the loop

        # 3. Transcribe the audio
        print("Processing audio... ")
        try:
            text = r.recognize_google(audio)
            
            # 4. Display the result and respond
            print(f"You said: '{text}'")
            
            # Simple command check (e.g., to stop the program)
            if "stop listening" in text.lower() or "exit program" in text.lower():
                speak("Stop command received. Shutting down.")
                break
            
            # Simple confirmation response
            speak(f"I heard you say: {text}. What would you like to do next?")

        except sr.UnknownValueError:
            error_message = "Sorry, I could not understand the audio. Please speak clearly."
            speak(error_message)
        except sr.RequestError as e:
            error_message = f"I am unable to connect to the speech service. Check your internet connection."
            speak(error_message)
            print(f"Detailed error: {e}")
        
        print("-" * 30)

if __name__ == "__main__":
    try:
        listen_and_transcribe()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Goodbye!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")