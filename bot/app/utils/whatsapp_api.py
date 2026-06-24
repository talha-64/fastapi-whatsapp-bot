import requests
import os
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_ID")

URL = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"

def get_headers():
    return {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

def send_message(phone: str, text: str):
    payload = {
        "messaging_product": "whatsapp",
        "to": phone,
        "type": "text",
        "text": {"body": text}
    }
    try:
        response = requests.post(URL, json=payload, headers=get_headers())
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def send_interactive_buttons(phone: str, body_text: str, button_titles: list):
    """
    Sends up to 3 interactive reply buttons to WhatsApp.
    button_titles: List of strings e.g., ["Account Balance", "Transactions", "Profile"]
    """
    buttons = []
    for idx, title in enumerate(button_titles):
        buttons.append({
            "type": "reply",
            "reply": {
                "id": f"btn_{idx+1}",
                "title": title[:20]
            }
        })

    payload = {
        "messaging_product": "whatsapp",
        "to": phone,
        "type": "interactive",
        "interactive": {
            "type": "button",
            "body": {"text": body_text},
            "action": {"buttons": buttons}
        }
    }
    try:
        response = requests.post(URL, json=payload, headers=get_headers())
        return response.json()
    except Exception as e:
        return {"error": str(e)}