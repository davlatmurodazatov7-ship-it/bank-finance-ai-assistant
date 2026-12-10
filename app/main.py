
import os
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI(
    title="Bank & Finance AI Assistant",
    description="Multilingual banking and finance assistant",
    version="0.1.0",
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    language: Literal["uz", "ru", "en"] = "uz"


class LoanRequest(BaseModel):
    principal: float = Field(gt=0)
    annual_rate: float = Field(ge=0, le=1000)
    months: int = Field(gt=0, le=600)


class DepositRequest(BaseModel):
    principal: float = Field(gt=0)
    annual_rate: float = Field(ge=0, le=1000)
    months: int = Field(gt=0, le=600)
    compound: bool = True


@app.get("/")
def home():
    return FileResponse("app/static/index.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/loan/calculate")
def calculate_loan(data: LoanRequest):
    rate = data.annual_rate / 100 / 12

    if rate == 0:
        payment = data.principal / data.months
    else:
        factor = (1 + rate) ** data.months
        payment = data.principal * rate * factor / (factor - 1)

    total = payment * data.months

    return {
        "monthly_payment": round(payment, 2),
        "total_payment": round(total, 2),
        "total_interest": round(total - data.principal, 2),
    }


@app.post("/api/deposit/calculate")
def calculate_deposit(data: DepositRequest):
    rate = data.annual_rate / 100 / 12

    if data.compound:
        final = data.principal * ((1 + rate) ** data.months)
    else:
        final = data.principal * (
            1 + data.annual_rate / 100 * data.months / 12
        )

    return {
        "final_amount": round(final, 2),
        "interest_earned": round(final - data.principal, 2),
    }


@app.post("/api/chat")
async def chat(data: ChatRequest):
    api_key = os.getenv("ANTHROPIC_API_KEY", "").strip()

    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="AI API key is not configured."
        )

    try:
        from anthropic import Anthropic

        client = Anthropic(api_key=api_key)

        languages = {
            "uz": "Uzbek",
            "ru": "Russian",
            "en": "English",
        }

        response = client.messages.create(
            model=os.getenv(
                "ANTHROPIC_MODEL",
                "claude-3-5-haiku-latest"
            ),
            max_tokens=900,
            system=(
                "You are a banking and finance educational assistant. "
                f"Reply in {languages[data.language]}. "
                "Never request passwords, PINs, CVVs or SMS codes. "
                "Do not provide personalized financial advice."
            ),
            messages=[
                {"role": "user", "content": data.message}
            ],
        )

        answer = "".join(
            block.text
            for block in response.content
            if getattr(block, "type", None) == "text"
        )

        return {"answer": answer}

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable."
        )
