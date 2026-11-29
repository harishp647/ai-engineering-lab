import unittest
from unittest.mock import patch, Mock
from agent import build_agent, parse_route

class AgentTests(unittest.TestCase):
    def test_allowlist(self):
        self.assertEqual(parse_route(" MONITOR\n"), "monitor")
        with self.assertRaises(ValueError):
            parse_route("delete files")

    @patch("agent.requests.get")
    @patch("agent.generate", return_value={"answer": "monitor"})
    def test_monitor(self, generate, get):
        get.return_value = Mock()
        get.return_value.json.return_value = {"cpu_temperature_c": 49}
        result = build_agent("127.0.0.1").invoke({"question": "CPU temperature?"})
        self.assertEqual(result["details"]["cpu_temperature_c"], 49)
        self.assertEqual(result["trace"], ["router: monitor", "execute: monitor"])
        get.assert_called_once_with("http://127.0.0.1:8000/system-info", timeout=15)

    @patch("agent.generate", return_value={"answer": "unknown"})
    def test_invalid_route(self, generate):
        result = build_agent("127.0.0.1").invoke({"question": "hello"})
        self.assertIn("error", result)
        self.assertEqual(result["trace"], ["router: failed"])

    def test_missing_pdf(self):
        result = build_agent("127.0.0.1").invoke({"question": "PDF?", "override": "rag"})
        self.assertIn("Upload and index", result["error"])

if __name__ == "__main__":
    unittest.main()
