import json
import os
import time
import urllib.request
import urllib.parse
import sqlite3

def api(method, **data):
    token = os.environ["BOT_TOKEN"]
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{method}",
        json.dumps(data).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as response:
        result = json.load(response)
    if not result["ok"]:
        raise RuntimeError("Telegram API error")
    return result["result"]

def run(handler):
    offset = 0
    while True:
        try:
            updates = api("getUpdates", offset=offset, timeout=25)
            for update in updates:
                offset = update["update_id"] + 1
                msg = update.get("message", {})
                if msg.get("chat", {}).get("type") != "private":
                    continue
                chat = msg["chat"]["id"]
                try:
                    reply = handler(chat, msg.get("text", ""))
                    api("sendMessage", chat_id=chat, text=reply[:4000])
                except Exception:
                    api("sendMessage", chat_id=chat, text="Request failed. Please retry.")
        except (OSError, RuntimeError, ValueError):
            time.sleep(3)

import csv
from pathlib import Path

QUESTIONS = ["Your name or alias?", "Your favorite programming language?", "What would you like to learn?"]

class Survey:
    def __init__(self, path="survey.sqlite"):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS responses (chat INTEGER PRIMARY KEY, answers TEXT)")
        self.sessions = {}
    def handle(self, chat, text):
        text = text.strip()
        if text == "/start":
            self.sessions[chat] = []
            return "Demo survey. Answers are stored locally. Type /cancel anytime or /delete to erase saved answers. " + QUESTIONS[0]
        if text in ("/cancel", "/delete"):
            self.sessions.pop(chat, None)
            if text == "/delete":
                with self.db:
                    self.db.execute("DELETE FROM responses WHERE chat=?", (chat,))
            return "Cancelled." if text == "/cancel" else "Saved answers deleted."
        if text == "/export" and str(chat) == os.getenv("ADMIN_CHAT_ID"):
            self.export("responses.csv")
            return "CSV saved on the server. Access it locally as administrator."
        if chat not in self.sessions:
            return "Use /start to begin."
        if not text or text.startswith("/") or len(text)>500:
            return "Please enter a response of 1–500 characters."
        answers = self.sessions[chat]
        answers.append(text)
        if len(answers) < len(QUESTIONS):
            return QUESTIONS[len(answers)]
        with self.db:
            self.db.execute("INSERT OR REPLACE INTO responses VALUES (?,?)", (chat,json.dumps(answers)))
        del self.sessions[chat]
        return "Thank you! Survey saved."
    def export(self, path):
        def safe(value):
            return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) else value
        with Path(path).open("w",encoding="utf-8-sig",newline="") as f:
            writer = csv.writer(f)
            writer.writerow(QUESTIONS)
            for (answers,) in self.db.execute("SELECT answers FROM responses"):
                writer.writerow([safe(v) for v in json.loads(answers)])

if __name__ == "__main__":
    run(Survey().handle)
