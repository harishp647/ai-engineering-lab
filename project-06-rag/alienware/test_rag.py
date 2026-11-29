import unittest
import numpy as np
from rag import retrieve, build_prompt

class Encoder:
    def encode(self, texts, **kwargs):
        return np.array([[1.0, 0.0]])

class RagTests(unittest.TestCase):
    def test_retrieval(self):
        chunks = [{"page": 1, "text": "Java"}, {"page": 2, "text": "Python"}]
        hits = retrieve("Java", chunks, np.eye(2), Encoder(), 1)
        self.assertEqual(hits[0]["page"], 1)

    def test_budget(self):
        hits = [{"page": i, "text": "x" * 450} for i in range(1, 4)]
        prompt, used = build_prompt("x" * 400, hits)
        self.assertLessEqual(len(prompt), 2000)
        self.assertTrue(used)
        self.assertIn("[p. 1]", prompt)

    def test_blank_question(self):
        with self.assertRaises(ValueError):
            build_prompt(" ", [])

if __name__ == "__main__":
    unittest.main()
