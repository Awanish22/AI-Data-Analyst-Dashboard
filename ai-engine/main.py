from fastapi import FastAPI
from routes import upload, chat
from dotenv import load_dotenv
import os

load_dotenv()

GROK_API_KEY = os.getenv("GROK_API_KEY")
app = FastAPI()
dataset = None
app.include_router(upload.router)
app.include_router(chat.router)

@app.get("/")
def root():
    return {"message": "AI Engine Running"}