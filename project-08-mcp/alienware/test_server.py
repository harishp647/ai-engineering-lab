import unittest
from unittest.mock import patch
import server

class Tests(unittest.TestCase):
    @patch("server.requests.get")
    def test_monitor(self, get):
        get.return_value.json.return_value = {"cpu_temperature_c": 49}
        self.assertEqual(server.get_system_info()["cpu_temperature_c"], 49)
        get.return_value.raise_for_status.assert_called_once()

    @patch("server.requests.post")
    def test_generate(self, post):
        post.return_value.json.return_value = {"answer": "hello"}
        self.assertEqual(server.generate_text("hello")["answer"], "hello")

    def test_blank(self):
        with self.assertRaises(ValueError):
            server.generate_text(" ")

if __name__ == "__main__":
    unittest.main()
