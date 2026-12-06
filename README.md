# anketa-telegram-bot

AI-assisted Python learning project for Ismatullayev Kamronbek.

Step-by-step survey with local SQLite storage, cancellation, deletion and Excel-compatible CSV export. Set ADMIN_CHAT_ID for admin-only /export. Do not collect confidential data in the demo.

## Run
Python 3.10+, no external packages. Create a bot with BotFather and set BOT_TOKEN as an environment variable. Never commit tokens.

```bash
python main.py
```

## Tests
```bash
python -m unittest -v
```

Live Telegram integration requires your own token and internet; unit tests run offline.
