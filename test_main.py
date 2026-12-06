from main import Survey
import unittest
import tempfile
from pathlib import Path
class SurveyTests(unittest.TestCase):
    def test_submission_and_delete(self):
        app=Survey(":memory:")
        app.handle(1,"/start")
        for text in ("Alias","Python","APIs"):
            result=app.handle(1,text)
        self.assertIn("saved",result)
        self.assertEqual(app.db.execute("SELECT COUNT(*) FROM responses").fetchone()[0],1)
        app.handle(1,"/delete")
        self.assertEqual(app.db.execute("SELECT COUNT(*) FROM responses").fetchone()[0],0)
    def test_export(self):
        app=Survey(":memory:")
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"responses.csv"
            app.export(path)
            self.assertIn("favorite",path.read_text(encoding="utf-8-sig"))
