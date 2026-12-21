import os
import threading
import urllib.parse
import requests
import base64
import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.clock import Clock
from jnius import autoclass

# आपकी API Key यहाँ डालें
GEMINI_KEY = "AQ.Ab8RN6J-H3YJZUK4oF60h5XOiMhoE1zfIIT6yJG1__BDN7K9EQ"

# हैकर डार्क थीम बैकग्राउंड (Pitch Black)
Window.clearcolor = (0.02, 0.04, 0.03, 1)

PythonActivity = autoclass('org.kivy.android.PythonActivity')
TextToSpeech = autoclass('android.speech.tts.TextToSpeech')
Locale = autoclass('java.util.Locale')
Intent = autoclass('android.content.Intent')
Uri = autoclass('android.net.Uri')
RecognizerIntent = autoclass('android.speech.RecognizerIntent')

class SiriHackerApp(App):
    def build(self):
        self.root_layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        
        self.header = Label(
            text="[SYSTEM ONLINE // DHANANJAY BOSS]\nSIRI AI v2.0 // STATUS: ACTIVE",
            font_size='16sp',
            color=(0, 1, 0.4, 1),
            size_hint=(1, 0.15),
            halign='center'
        )
        
        self.status_label = Label(
            text="> Namaste Dhananjay Boss!\n> Waiting for voice command...",
            font_size='20sp',
            color=(0.1, 1, 0.5, 1),
            size_hint=(1, 0.45),
            halign='center',
            valign='middle'
        )
        self.status_label.bind(size=self.status_label.setter('text_size'))

        self.listen_btn = Button(
            text="[ TAP TO SPEAK / बोलें ]",
            font_size='22sp',
            bold=True,
            size_hint=(1, 0.18),
            background_normal='',
            background_color=(0, 0.7, 0.3, 1),
            color=(0, 0, 0, 1)
        )
        self.listen_btn.bind(on_press=self.start_listening)

        self.quick_grid = GridLayout(cols=4, spacing=10, size_hint=(1, 0.15))
        actions = [
            ("YouTube", self.open_youtube),
            ("Call", self.open_dialer),
            ("WhatsApp", self.open_whatsapp),
            ("Weather", self.check_weather)
        ]
        for label_text, func in actions:
            btn = Button(
                text=label_text,
                font_size='15sp',
                background_normal='',
                background_color=(0.05, 0.2, 0.1, 1),
                color=(0, 1, 0.4, 1)
            )
            btn.bind(on_press=func)
            self.quick_grid.add_widget(btn)

        self.root_layout.add_widget(self.header)
        self.root_layout.add_widget(self.status_label)
        self.root_layout.add_widget(self.listen_btn)
        self.root_layout.add_widget(self.quick_grid)

        self.tts = TextToSpeech(PythonActivity.mActivity, None)
        Clock.schedule_once(lambda dt: self.speak("Namaste Dhananjay Boss, Siri system online. Bataiye kya hukm hai?"), 2)
        return self.root_layout

    def speak(self, text):
        clean_text = text.replace("*", "").replace("#", "")
        self.status_label.text = f"> Siri:\n{clean_text}"
        self.tts.setLanguage(Locale("hi", "IN"))
        self.tts.speak(clean_text, TextToSpeech.QUEUE_FLUSH, None, None)

    def start_listening(self, instance):
        self.status_label.text = "> Listening Dhananjay Boss..."
        intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
        intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
        intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE, "hi-IN")
        
        from android import activity
        activity.unbind(on_activity_result=self.on_voice_result)
        activity.bind(on_activity_result=self.on_voice_result)
        PythonActivity.mActivity.startActivityForResult(intent, 101)

    def on_voice_result(self, requestCode, resultCode, intent):
        if requestCode == 101 and resultCode == -1 and intent is not None:
            results = intent.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)
            if results and results.size() > 0:
                query = results.get(0).lower()
                Clock.schedule_once(lambda dt: self.process_command(query), 0)

    def open_url(self, url):
        intent = Intent(Intent.ACTION_VIEW, Uri.parse(url))
        PythonActivity.mActivity.startActivity(intent)

    def open_youtube(self, instance=None):
        self.speak("YouTube khol rahi hoon Dhananjay Boss.")
        self.open_url("https://youtube.com")

    def open_dialer(self, instance=None):
        self.speak("Dialer khol rahi hoon Dhananjay Boss.")
        self.open_url("tel:")

    def open_whatsapp(self, instance=None):
        self.speak("WhatsApp khol rahi hoon Dhananjay Boss.")
        self.open_url("https://wa.me")

    def check_weather(self, instance=None):
        threading.Thread(target=self.fetch_weather, args=("Dulhin Bazar",)).start()

    def fetch_weather(self, city):
        try:
            w_url = base64.b64decode("aHR0cHM6Ly93dHRyLmluLw==").decode() + urllib.parse.quote(city) + "?format=%C+%t"
            res = requests.get(w_url, timeout=10).text.strip()
            msg = f"Dhananjay Boss, abhi {city} ka mausam {res} hai."
        except Exception:
            msg = "Sorry Dhananjay Boss, mausam ki jankari nahi mil payi."
        Clock.schedule_once(lambda dt: self.speak(msg), 0)

    def process_command(self, query):
        self.status_label.text = f"> Command:\n{query}"
        
        if any(w in query for w in ["mahila mitra", "महिला मित्र", "indu", "इंदु"]):
            self.speak("Dhananjay Boss ki khaas mahila mitra ka naam Indu ji hai.")
        elif any(w in query for w in ["best friend", "बेस्ट फ्रेंड", "golden", "गोल्डन", "dost", "दोस्त"]):
            self.speak("Dhananjay Boss ke male best friend ka naam Golden Jatav hai, aur unki mahila mitra Indu ji hain.")
        elif any(w in query for w in ["study", "padhai", "पढ़ाई", "12th", "10th", "exam"]):
            self.speak("Dhananjay Boss ne 10th pass kar li hai aur 2028 me 12th ka exam denge.")
        elif any(w in query for w in ["date of birth", "dob", "birthday", "जन्मतिथि"]):
            self.speak("Dhananjay Boss ki date of birth 6 October 2008 hai.")
        elif any(w in query for w in ["weather", "mausam", "मौसम"]):
            self.check_weather()
        elif "instagram" in query or "इंस्टाग्राम" in query:
            self.speak("Instagram khol rahi hoon Dhananjay Boss.")
            self.open_url("https://instagram.com")
        elif "youtube" in query or "यूट्यूब" in query or "गाना" in query:
            term = query.replace("youtube", "").replace("यूट्यूब", "").replace("पर", "").replace("चलाओ", "").strip()
            if term:
                self.speak(f"YouTube par {term} search kar rahi hoon Dhananjay Boss.")
                q = urllib.parse.quote(term)
                yt = base64.b64decode("aHR0cHM6Ly93d3cueW91dHViZS5jb20vcmVzdWx0cz9zZWFyY2hfcXVlcnk9").decode() + q
                self.open_url(yt)
            else:
                self.open_youtube()
        elif "search" in query or "google" in query or "सर्च" in query or "गूगल" in query:
            term = query.replace("search", "").replace("google", "").replace("सर्च", "").replace("गूगल", "").replace("करो", "").strip()
            self.speak(f"Google par {term} search kar rahi hoon Dhananjay Boss.")
            q = urllib.parse.quote(term)
            g = base64.b64decode("aHR0cHM6Ly93d3cuZ29vZ2xlLmNvbS9zZWFyY2g/cT0=").decode() + q
            self.open_url(g)
        elif "call" in query or "कॉल" in query:
            digits = "".join(filter(str.isdigit, query))
            if len(digits) >= 10:
                self.speak(f"Dhananjay Boss, {digits} par call laga rahi hoon.")
                self.open_url(f"tel:{digits}")
            else:
                self.open_dialer()
        else:
            threading.Thread(target=self.ask_gemini, args=(query,)).start()

    def ask_gemini(self, question):
        base = base64.b64decode("aHR0cHM6Ly9nZW5lcmF0aXZlbGFuZ3VhZ2UuZ29vZ2xlYXBpcy5jb20=").decode()
        url = base + "/v1beta/models/gemini-3.5-flash-lite:generateContent?key=" + GEMINI_KEY.strip()
        prompt = f"Tum Siri ho, Dhananjay Boss ki personal AI assistant. Unhe hamesha Dhananjay Boss kehkar bulana. Unki mahila mitra Indu ji hain, best friend Golden Jatav hain, unhone 10th pass ki hai aur 2028 me 12th ka exam denge, aur unki DOB 6 October 2008 hai. Chhota aur seedha jawab Hindi me do: {question}"
        try:
            res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=15).json()
            reply = res["candidates"][0]["content"]["parts"][0]["text"]
        except Exception:
            reply = "Maaf kijiye Dhananjay Boss, network me dikkat hai."
        Clock.schedule_once(lambda dt: self.speak(reply), 0)

if __name__ == '__main__':
    SiriHackerApp().run()
