from questions import QUESTIONS,validate
import csv,io
class Survey:
    def __init__(self,store): self.store=store
    def next(self,uid):
        n=len(self.store.get(uid))
        return QUESTIONS[n] if n<len(QUESTIONS) else "Survey complete."
    def answer(self,uid,text):
        answers=self.store.get(uid)
        if len(answers)>=len(QUESTIONS): raise ValueError("Survey complete; use /reset to restart")
        answers.append(validate(text)); self.store.save(uid,answers)
        return self.next(uid)
    def export(self,uid):
        buf=io.StringIO(); writer=csv.writer(buf)
        writer.writerow(["Question","Answer"])
        for q,a in zip(QUESTIONS,self.store.get(uid)):
            writer.writerow([q, "'" + a if a.startswith(("=", "+", "-", "@", chr(9), chr(13), chr(10))) else a])
        return buf.getvalue()
