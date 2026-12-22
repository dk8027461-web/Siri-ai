import flet as ft
import requests
import base64
import urllib.parse
import datetime

# आपकी API Key यहाँ डालें
GEMINI_KEY = "AQ.Ab8RN6J-H3YJZUK4oF60h5XOiMhoE1zfIIT6yJG1__BDN7K9EQ"

def main(page: ft.Page):
    page.title = "Siri AI - Dhananjay Boss"
    page.bgcolor = "#050A07"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20

    status_text = ft.Text(
        value="> Namaste Dhananjay Boss!\n> Siri AI System Online & Ready...",
        color="#00FF66",
        size=18,
        weight=ft.FontWeight.BOLD,
    )

    user_input = ft.TextField(
        hint_text="Yahan likhein ya mic se bolein...",
        border_color="#00FF66",
        color="#00FF66",
        expand=True,
    )

    def reply_boss(msg):
        status_text.value = f"> Siri:\n{msg}"
        page.update()

    def ask_ai(question):
        base = base64.b64decode("aHR0cHM6Ly9nZW5lcmF0aXZlbGFuZ3VhZ2UuZ29vZ2xlYXBpcy5jb20=").decode()
        url = base + "/v1beta/models/gemini-3.5-flash-lite:generateContent?key=" + GEMINI_KEY.strip()
        prompt = f"Tum Siri ho, Dhananjay Boss ki personal AI assistant. Unhe hamesha Dhananjay Boss kehkar bulana. Unki mahila mitra Indu ji hain, best friend Golden Jatav hain, unhone 10th pass ki hai aur 2028 me 12th ka exam denge, aur unki DOB 6 October 2008 hai. Chhota aur seedha jawab Hindi me do: {question}"
        try:
            res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=12).json()
            return res["candidates"][0]["content"]["parts"][0]["text"]
        except Exception:
            return "Dhananjay Boss, abhi internet band hai isliye offline commands hi chalengi."

    def handle_command(e=None):
        query = user_input.value.strip().lower()
        if not query:
            return
        user_input.value = ""
        page.update()

        if any(w in query for w in ["mahila mitra", "indu", "इंदु"]):
            reply_boss("Dhananjay Boss ki khaas mahila mitra ka naam Indu ji hai.")
        elif any(w in query for w in ["best friend", "golden", "गोल्डन", "dost"]):
            reply_boss("Dhananjay Boss ke male best friend ka naam Golden Jatav hai, aur unki mahila mitra Indu ji hain.")
        elif any(w in query for w in ["study", "padhai", "12th", "10th", "exam"]):
            reply_boss("Dhananjay Boss ne 10th pass kar li hai aur 2028 me 12th ka exam denge.")
        elif any(w in query for w in ["date of birth", "dob", "birthday"]):
            reply_boss("Dhananjay Boss ki date of birth 6 October 2008 hai.")
        elif any(w in query for w in ["time", "samay", "समय"]):
            reply_boss(f"Dhananjay Boss, abhi {datetime.datetime.now().strftime('%I:%M %p')} ho rahe hain.")
        elif "youtube" in query or "यूट्यूब" in query:
            reply_boss("YouTube khol rahi hoon Dhananjay Boss...")
            page.launch_url("https://youtube.com")
        elif "instagram" in query or "इंस्टाग्राम" in query:
            reply_boss("Instagram khol rahi hoon Dhananjay Boss...")
            page.launch_url("https://instagram.com")
        elif "whatsapp" in query or "व्हाट्सएप" in query:
            reply_boss("WhatsApp khol rahi hoon Dhananjay Boss...")
            page.launch_url("https://wa.me")
        elif "call" in query or "कॉल" in query:
            reply_boss("Dialer khol rahi hoon Dhananjay Boss...")
            page.launch_url("tel:")
        else:
            status_text.value = "> Thinking Dhananjay Boss..."
            page.update()
            reply_boss(ask_ai(query))

    send_btn = ft.ElevatedButton(
        text="SEND",
        bgcolor="#00FF66",
        color="#000000",
        on_click=handle_command,
    )

    quick_row = ft.Row(
        controls=[
            ft.OutlinedButton("YouTube", on_click=lambda _: page.launch_url("https://youtube.com")),
            ft.OutlinedButton("WhatsApp", on_click=lambda _: page.launch_url("https://wa.me")),
            ft.OutlinedButton("Call", on_click=lambda _: page.launch_url("tel:")),
            ft.OutlinedButton("Time", on_click=lambda _: reply_boss(f"Abhi {datetime.datetime.now().strftime('%I:%M %p')} ho rahe hain Dhananjay Boss.")),
        ],
        wrap=True,
    )

    page.add(
        ft.Text("[SYSTEM ONLINE // DHANANJAY BOSS]", color="#00FF66", size=16, weight=ft.FontWeight.BOLD),
        ft.Container(content=status_text, padding=15, border=ft.border.all(1, "#00FF66"), border_radius=10, expand=True),
        quick_row,
        ft.Row(controls=[user_input, send_btn]),
    )

ft.app(target=main)
