"""TextMood web ekranı. Çalıştırma: python web.py, ardından http://localhost:8080"""
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from ml_model import load_model, predict_mood
from utils import analyze_mood

PAGE_PATH = Path(__file__).with_name("index.html")
MAX_CHARS = 1000
MAX_BODY_BYTES = 20_000


def analyze(sentence, model):
    """İki yöntemin sonucunu sayfanın beklediği biçimde döndürür."""
    mood = analyze_mood(sentence).split()[0]
    result = {"rules": {"mood": mood}, "model": None}
    if model is not None:
        mood, probability = predict_mood(model, sentence)
        result["model"] = {"mood": mood, "probability": round(probability, 4)}
    return result


class Handler(BaseHTTPRequestHandler):
    model = None

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE_PATH.read_bytes(), "text/html; charset=utf-8")
        else:
            self._send_json(404, {"error": "Sayfa bulunamadı."})

    def do_POST(self):
        if self.path != "/api/analyze":
            self._send_json(404, {"error": "Sayfa bulunamadı."})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
        except ValueError:
            length = -1
        if not 0 <= length <= MAX_BODY_BYTES:
            self.close_connection = True
            self._send_json(413, {"error": "İstek çok büyük."})
            return
        try:
            sentence = json.loads(self.rfile.read(length))["sentence"]
        except (ValueError, KeyError, TypeError):
            sentence = None
        if not isinstance(sentence, str) or not sentence.strip():
            self._send_json(400, {"error": "Lütfen bir cümle yazın."})
        elif len(sentence) > MAX_CHARS:
            self._send_json(400, {"error": f"En fazla {MAX_CHARS} karakter yazabilirsiniz."})
        else:
            self._send_json(200, analyze(sentence, self.model))

    def _send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self._send(status, body, "application/json; charset=utf-8")

    def _send(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        """Yazılan cümleler ve istekler terminale dökülmez."""


def create_server(port, model):
    handler = type("TextMoodHandler", (Handler,), {"model": model})
    # Yalnızca bu bilgisayardan erişilir.
    return ThreadingHTTPServer(("127.0.0.1", port), handler)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    model = load_model()
    if model is None:
        print("ℹ️ Model kullanılamıyor, yalnızca kurallar çalışacak. Model için: pip install -r requirements-ml.txt")
    server = create_server(port, model)
    print(f"📊 TextMood hazır: http://localhost:{port} (durdurmak için Ctrl+C)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
