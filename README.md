# Bank & Finance AI Assistant

A multilingual (Uzbek, Russian, English) educational banking and finance assistant with:
- FastAPI backend and responsive web interface
- Optional Telegram bot connected to the same backend
- AI chat through the Anthropic API (optional; calculators work without AI)
- Loan and deposit calculators
- Basic financial-safety guidance

> Educational tool only. It is not a bank, does not provide personalized investment/legal/tax advice, and must not be used to approve loans or make financial decisions.

## Requirements
- Python 3.11+
- An Anthropic API key for AI chat (optional)
- A Telegram bot token for Telegram integration (optional)

A Claude web subscription is separate from API access. To enable AI chat, obtain an API key and configure `ANTHROPIC_API_KEY`.

## Quick start

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

Edit `.env`, then run:

```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

## Telegram bot (optional)

1. Create a bot with Telegram's official BotFather and copy its token.
2. Set `TELEGRAM_BOT_TOKEN` and `API_BASE_URL=http://127.0.0.1:8000` in `.env`.
3. In another terminal, run:

```bash
python bot.py
```

For a hosted deployment, set `API_BASE_URL` to your deployed HTTPS URL. Keep tokens private.

## API endpoints

- `GET /health`
- `POST /api/chat` — `{ "message": "...", "language": "uz|ru|en" }`
- `POST /api/loan/calculate` — `{ "principal": 10000000, "annual_rate": 24, "months": 12 }`
- `POST /api/deposit/calculate` — `{ "principal": 10000000, "annual_rate": 20, "months": 12, "compound": true }`

Swagger docs: http://127.0.0.1:8000/docs

## Project structure

```text
bank-finance-ai-assistant/
├── app/
│   ├── main.py
│   └── static/index.html
├── tests/test_calculators.py
├── bot.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Before publishing publicly
- Never commit `.env`, API keys, bot tokens, passwords, or customer data.
- Add a LICENSE file after choosing a license (MIT is a common permissive option).
- Add tests, deployment instructions, screenshots, and contribution guidelines.
- Use synthetic/demo data only. Do not connect real bank accounts or process card details.
