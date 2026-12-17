import os
from pathlib import Path
from typing import Dict, List

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"
SYSTEM_INSTRUCTION = (
    "Você é um assistente útil, claro e objetivo. "
    "Responda em português, de forma amigável e direta."
)

app = FastAPI(title="Chatbot Pixel com Gemini")

# Guarda o histórico em memória por session_id
# Formato: { "session_id": [types.Content(...), ...] }
conversations: Dict[str, List[types.Content]] = {}

STATIC_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def get_gemini_client() -> genai.Client:
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY não configurada no arquivo .env.",
        )
    return genai.Client(api_key=GEMINI_API_KEY)


class ChatRequest(BaseModel):
    session_id: str = Field(..., min_length=1)
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    reply: str
    session_id: str


@app.get("/")
def serve_home():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    user_message = payload.message.strip()
    if not user_message:
        raise HTTPException(status_code=400, detail="A mensagem não pode estar vazia.")

    history = conversations.setdefault(payload.session_id, [])

    # Adiciona a mensagem do usuário no histórico
    history.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_message)],
        )
    )

    try:
        client = get_gemini_client()
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=history,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
            ),
        )
        reply_text = response.text or "Não consegui gerar uma resposta agora."
    except HTTPException:
        history.pop()
        raise
    except Exception as exc:
        history.pop()
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao consultar a API do Gemini: {exc}",
        ) from exc

    # Salva a resposta do modelo no histórico
    history.append(
        types.Content(
            role="model",
            parts=[types.Part.from_text(text=reply_text)],
        )
    )

    return ChatResponse(reply=reply_text, session_id=payload.session_id)


@app.post("/api/reset")
def reset_chat(session_id: str):
    conversations.pop(session_id, None)
    return {"status": "ok"}
