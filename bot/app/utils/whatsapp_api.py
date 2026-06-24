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
    buttons = []
    for idx, title in enumerate(button_titles):
        buttons.append({
            "type": "reply",
            "reply": {
                "id": f"btn_{idx+1}",
                "title": title[:20]
            }
        })

    print(body_text)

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

def send_interactive_list(phone: str, body_text: str, button_text: str, menu_title: str, rows: list):
    payload = {
        "messaging_product": "whatsapp",
        "to": phone,
        "type": "interactive",
        "interactive": {
            "type": "list",
            "body": {
                "text": body_text
            },
            "action": {
                "button": button_text,
                "sections": [
                    {
                        "title": menu_title,
                        "rows": rows
                    }
                ]
            }
        }
    }
    
    try:
        response = requests.post(URL, json=payload, headers=get_headers())
        result = response.json()
        
        print("List Send Status:", response.status_code)
        print("List Send Response:", result)
        
        return result
    except Exception as e:
        print("Error sending interactive list:", e)
        return {"error": str(e)}
