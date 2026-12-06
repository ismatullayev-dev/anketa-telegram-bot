import io
def commands(survey):
    async def start(u,c): await u.message.reply_text("Your answers are stored locally. /answer TEXT /export /reset /delete\n"+survey.next(u.effective_user.id))
    async def answer(u,c):
        try: await u.message.reply_text(survey.answer(u.effective_user.id," ".join(c.args)))
        except ValueError as exc: await u.message.reply_text(str(exc))
    async def reset(u,c):
        survey.store.delete(u.effective_user.id); await u.message.reply_text(survey.next(u.effective_user.id))
    async def delete(u,c):
        survey.store.delete(u.effective_user.id); await u.message.reply_text("Your answers were deleted.")
    async def export(u,c):
        data=io.BytesIO(survey.export(u.effective_user.id).encode("utf-8")); data.name="survey.csv"
        await u.message.reply_document(data)
    return {"start":start,"answer":answer,"reset":reset,"delete":delete,"export":export}
