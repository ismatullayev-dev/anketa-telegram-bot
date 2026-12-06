# Anketa boti — V2.0

Ismatullayev Kamronbekning dastlabki loyiha g‘oyasi asosida qayta tiklangan amaliy loyiha.

## Imkoniyatlar
So‘rovnoma, javoblarni tekshirish va saqlash, CSV faylga chiqarish, qayta boshlash va o‘chirish.

Buyruqlar: /start, /answer TEXT, /export, /reset, /delete.

## Fayllar tuzilishi
bot_v2.py, config.py, handlers.py, questions.py, service.py, storage.py, telegram_client.py, test_v2.py.

Sozlamalar, ulanish, buyruqlar, asosiy mantiq va testlar alohida fayllarda. Avvalgi dastur saqlangan.

## Ishga tushirish
Python 3.10+.
```bash
pip install -r requirements.txt
```
BotFather bergan tokenni BOT_TOKEN muhit o‘zgaruvchisida sozlang. Tokenni GitHub’ga yuklamang.
```bash
python bot_v2.py
python -m unittest discover -v
```

Ishlaydigan Telegram bot uchun token va internet kerak.
