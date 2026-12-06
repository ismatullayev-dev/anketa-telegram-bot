QUESTIONS = ("What is your name?", "What is your preferred course?", "What is your experience level?")
def validate(answer):
    answer=answer.strip()
    if not 1 <= len(answer) <= 200: raise ValueError("Answer must be 1–200 characters")
    return answer
