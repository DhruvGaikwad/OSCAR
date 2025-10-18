import speech_recognition as sr
from serpapi import GoogleSearch
import webbrowser
import time
from plyer import notification

close = ("terminate", "termina","close","exit","bye")

recognizer = sr.Recognizer()

def listen_once():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)
        try:
            return recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            return None

print("Oscar is listening... Say 'oscar' to wake me up.")

while True:
    heard = listen_once()
    if heard is None:
        continue

    heardl = heard.lower()

    if heardl in close:
        notification.notify(
            title="OSCAR",
            message="BYEZ",
            timeout=5
        )
        time.sleep(3)
        break

    if "oscar" in heardl:
        notification.notify(
            title="OSCAR",
            message="Yes? I'm listening...",
            timeout=2
        )
        time.sleep(2)
        print("Yes? I'm listening...")

        query = listen_once()
        if query:
            print(f"You said: {query}")

            
            params = {
                "q": query,
                "engine": "google",
                "api_key": "f3983c9f7890f9011abb6a26b78591f60895a218dbb8f066e645e2fe034ffcec"
            }
            search = GoogleSearch(params)
            results = search.get_dict()
            webbrowser.open(results['organic_results'][0]['link'])
               
    print("Oscar is listening again...")
