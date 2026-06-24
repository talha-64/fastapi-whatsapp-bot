from fastapi import APIRouter, Request, Depends
from fastapi.responses import PlainTextResponse
from sqlalchemy.orm import Session
from bot.app.bot_logic import handle_message
from bot.app.database.database import get_db
import os

router = APIRouter()
VERIFY_TOKEN = os.getenv("SECRET_KEY")

@router.get("/webhook")
async def verify_webhook(request: Request):
    params = request.query_params
    mode = params.get("hub.mode")
    token = params.get("hub.verify_token")
    challenge = params.get("hub.challenge")
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return PlainTextResponse(content=challenge)
    return {"error": "verification failed"}

# @router.post("/webhook")
# async def receive_message(request: Request, db: Session = Depends(get_db)):
#     data = await request.json()
#     try:
#         value = data["entry"][0]["changes"][0]["value"]
#         messages = value.get("messages")

#         if not messages:
#             return {"status": "no message event"}

#         message = messages[0]
#         phone = message["from"]
#         msg_type = message.get("type")


#         if msg_type == "interactive":
#             interactive_type = message["interactive"]["type"]
            
#             if interactive_type == "button_reply":
#                 text = message["interactive"]["button_reply"]["title"]
#             elif interactive_type == "list_reply":
#                 text = message["interactive"]["list_reply"]["id"]

#         elif msg_type == "text":
#             text = message.get("text", {}).get("body", "")
#         else:
#             return {"status": "unsupported message type"}

#         await handle_message(db, phone, text)

#         return {"status": "ok"}
#     except Exception as e:
#         print("Error in webhook route:", e)
#         return {"status": "error"}

@router.post("/webhook")
async def receive_message(request: Request, db: Session = Depends(get_db)):
    data = await request.json()
    print("📥 INCOMING WEBHOOK DATA:", data) # <-- Debug incoming payload
    try:
        value = data["entry"][0]["changes"][0]["value"]
        messages = value.get("messages")

        if not messages:
            print("⚠️ No message object found in webhook payload")
            return {"status": "no message event"}

        message = messages[0]
        phone = message["from"]
        msg_type = message.get("type")

        text = ""

        if msg_type == "interactive":
            interactive_type = message["interactive"]["type"]
            if interactive_type == "button_reply":
                text = message["interactive"]["button_reply"]["title"]
            elif interactive_type == "list_reply":
                text = message["interactive"]["list_reply"]["id"]

        elif msg_type == "text":
            text = message.get("text", {}).get("body", "")
        else:
            print(f"⚠️ Unsupported msg_type: {msg_type}")
            return {"status": "unsupported message type"}

        print(f"📱 Processing text: '{text}' from phone: {phone}")
        
        # This is where we trace if bot_logic fails
        await handle_message(db, phone, text)

        print("✅ Message handled successfully!")
        return {"status": "ok"}
    except Exception as e:
        import traceback
        print("❌ CRITICAL ERROR IN WEBHOOK ROUTE:")
        traceback.print_exc() # <-- Prints the exact file line number causing the crash
        return {"status": "error", "details": str(e)}