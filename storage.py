import sqlite3,json
from contextlib import closing
class Store:
    def __init__(self,path="survey_v2.db"):
        self.path=path
        with closing(sqlite3.connect(path)) as db,db:
            db.execute("CREATE TABLE IF NOT EXISTS surveys(uid INTEGER PRIMARY KEY, answers TEXT NOT NULL)")
    def get(self,uid):
        with closing(sqlite3.connect(self.path)) as db:
            row=db.execute("SELECT answers FROM surveys WHERE uid=?",(uid,)).fetchone()
            return json.loads(row[0]) if row else []
    def save(self,uid,answers):
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("INSERT INTO surveys VALUES(?,?) ON CONFLICT(uid) DO UPDATE SET answers=excluded.answers",(uid,json.dumps(answers)))
    def delete(self,uid):
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("DELETE FROM surveys WHERE uid=?",(uid,))
