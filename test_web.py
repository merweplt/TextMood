import json
import threading
import unittest
from http.client import HTTPConnection

from ml_model import load_model
from web import MAX_BODY_BYTES, MAX_CHARS, analyze, create_server

model = load_model()


class WebTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server(0, None)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def request(self, method, path, body=None, headers={}):
        connection = HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        self.addCleanup(connection.close)
        connection.request(method, path, body, headers)
        response = connection.getresponse()
        return response.status, response.read().decode("utf-8")

    def analyze(self, data):
        status, body = self.request("POST", "/api/analyze", json.dumps(data))
        return status, json.loads(body)

    def test_page_opens(self):
        status, body = self.request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn("TextMood", body)

    def test_other_files_are_not_served(self):
        self.assertEqual(self.request("GET", "/web.py")[0], 404)
        self.assertEqual(self.request("GET", "/../README.md")[0], 404)

    def test_works_without_model(self):
        self.assertEqual(
            self.analyze({"sentence": "Mutlu değilim"}),
            (200, {"rules": {"mood": "Negatif"}, "model": None}),
        )

    def test_invalid_input_is_rejected(self):
        for data in ({"sentence": "  "}, {"sentence": 5}, {}, [], {"sentence": "a" * (MAX_CHARS + 1)}):
            with self.subTest(str(data)[:30]):
                status, body = self.analyze(data)
                self.assertEqual(status, 400)
                self.assertIn("error", body)
        self.assertEqual(self.request("POST", "/api/analyze", "{bozuk")[0], 400)

    def test_large_request_is_rejected(self):
        headers = {"Content-Length": str(MAX_BODY_BYTES + 1)}
        self.assertEqual(self.request("POST", "/api/analyze", headers=headers)[0], 413)

    @unittest.skipIf(model is None, "requirements-ml.txt kurulu değil")
    def test_model_result(self):
        result = analyze("Berbat bir ürün, iki günde bozuldu, iade ettim", model)["model"]
        self.assertEqual(result["mood"], "Negatif")
        self.assertGreater(result["probability"], 0.5)


if __name__ == "__main__":
    unittest.main()
