import unittest,tempfile
from pathlib import Path
from service import Survey
from storage import Store
class Tests(unittest.TestCase):
    def test_flow(self):
        with tempfile.TemporaryDirectory() as d:
            s=Survey(Store(Path(d)/"test.db"))
            for answer in ["Alice","Python","Beginner"]: s.answer(1,answer)
            self.assertEqual(s.next(1),"Survey complete.")
            self.assertIn("Alice",s.export(1))
            self.assertNotIn("Alice",s.export(2))
            s.store.delete(1)
            self.assertEqual(s.store.get(1),[])
    def test_empty(self):
        with tempfile.TemporaryDirectory() as d:
            s=Survey(Store(Path(d)/"test.db"))
            with self.assertRaises(ValueError): s.answer(1," ")
