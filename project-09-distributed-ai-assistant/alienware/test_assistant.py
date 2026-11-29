import unittest
from types import SimpleNamespace
from assistant import parse_route, unpack

class Tests(unittest.TestCase):
    def test_route(self):
        self.assertEqual(parse_route(" VISION "), "vision")
    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse_route("shell")
    def test_text_result(self):
        self.assertEqual(unpack(SimpleNamespace(isError=False, structuredContent=None, content=[SimpleNamespace(type="text", text='{"status":"online"}')])), {"status":"online"})
    def test_error(self):
        with self.assertRaises(RuntimeError):
            unpack(SimpleNamespace(isError=True, content=[SimpleNamespace(text="offline")]))

if __name__ == "__main__":
    unittest.main()
