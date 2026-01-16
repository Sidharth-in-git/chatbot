from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import google.genai as genai
import os
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found in environment variables")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request and response models
class ChatRequest(BaseModel):
    message: str
    history: List[str] = []

class ChatResponse(BaseModel):
    reply: str

@app.get("/")
def read_root():
    return {"message": "Gemini AI Chatbot Backend Running"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    try:
        if not request.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")

        # Combine history + current message into a single prompt
        prompt_parts = []
        for h in request.history:
            prompt_parts.append(h)

        prompt_parts.append(request.message)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt_parts
        )

        reply_text = response.text

        return ChatResponse(reply=reply_text)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
