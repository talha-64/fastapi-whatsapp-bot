from fastapi import FastAPI
from bot.routes.webhook import router as webhook_router

app = FastAPI(
    title="WhatsApp Banking Bot",
    description="A FastAPI-based chatbot with PostgreSQL backend",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "WhatsApp Banking Bot is running 🚀"
    }

app.include_router(webhook_router)