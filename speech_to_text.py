import speech_recognition as sr
print(sr.Microphone.list_microphone_names())

def main():
    recognizer = sr.Recognizer()
    mic = sr.Microphone(device_index=1)  # Try 0, 1, 2, etc.

    print("Say something! (Press Ctrl+C to exit)")
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        while True:
            print("Listening...")
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                text = recognizer.recognize_google(audio)
                print("You said:", text)
            except sr.WaitTimeoutError:
                print("Didn't hear anything. Please try again.")
            except sr.UnknownValueError:
                print("Sorry, I could not understand the audio.")
            except sr.RequestError:
                print("Sorry, there was an error with the speech recognition service.")

if __name__ == "__main__":
    main()