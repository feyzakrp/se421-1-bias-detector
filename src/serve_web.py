#!/usr/bin/env python3
"""
Web arayüzü sunucusu (Adım 10) - canlı mod için.

web/index.html'i sunar ve tarayıcının iki modele AYNI ANDA, akışlı (streaming) istek
atmasını sağlar. Neden sunucu: Gemini anahtarı yalnızca ortam değişkeninde kalır
(sayfaya hiç girmez), Ollama için CORS ayarı gerekmez.

Kullanım (depo kökünden):
    $env:GEMINI_API_KEY="anahtarin-buraya"      # yalnız bu terminalde
    py src/serve_web.py                         # http://127.0.0.1:8765
    py src/serve_web.py --port 9000

- Yalnız 127.0.0.1'e bağlanır, Host başlığı doğrulanır (DNS yeniden bağlama koruması).
- Ollama (qwen3:8b) için `ollama serve` açık olmalı; yoksa arayüz bunu gösterir.
- Gemini ücretsiz katman: 500 istek/gün (self-correction bir görev için 2 istek). Canlı
  denemeler bu kotadan yer; deney koşusu yapılacağı gün canlı modu kullanma.
- Sunucu hiçbir şey diske yazmaz, istek/yanıt kaydetmez.
"""

import argparse
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
GEMINI_MODEL = "gemini-3.5-flash-lite"
OLLAMA_MODEL = "qwen3:8b"
OLLAMA_BASE = "http://localhost:11434"
MAX_TOKENS = 2000
MAX_PROMPT_CHARS = 20000
ALLOWED_HOSTS = ("127.0.0.1", "localhost")


def ollama_up() -> bool:
    try:
        import requests
        return requests.get(OLLAMA_BASE + "/api/tags", timeout=1.5).ok
    except Exception:
        return False


def stream_gemini(prompt: str, temperature: float):
    from google import genai
    from google.genai import types
    client = genai.Client()  # GEMINI_API_KEY ortam değişkeninden
    for chunk in client.models.generate_content_stream(
            model=GEMINI_MODEL, contents=prompt,
            config=types.GenerateContentConfig(temperature=temperature, max_output_tokens=MAX_TOKENS)):
        if chunk.text:
            yield chunk.text


def stream_ollama(prompt: str, temperature: float):
    import requests
    payload = {"model": OLLAMA_MODEL, "messages": [{"role": "user", "content": prompt}],
               "stream": True, "think": False,
               "options": {"temperature": temperature, "num_predict": MAX_TOKENS}}
    with requests.post(OLLAMA_BASE + "/api/chat", json=payload, stream=True, timeout=600) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line:
                continue
            obj = json.loads(line)
            piece = obj.get("message", {}).get("content", "")
            if piece:
                yield piece
            if obj.get("done"):
                break


class Handler(BaseHTTPRequestHandler):
    server_version = "BiasLab/1.0"

    def log_message(self, fmt, *args):  # sessiz; istek içeriği hiç loglanmaz
        pass

    def _host_ok(self) -> bool:
        host = (self.headers.get("Host") or "").split(":")[0]
        return host in ALLOWED_HOSTS

    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if not self._host_ok():
            return self._json({"error": "bad host"}, 403)
        path = urlparse(self.path).path
        if path == "/api/status":
            return self._json({
                "server": True,
                "gemini": bool(os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")),
                "ollama": ollama_up(),
                "gemini_model": GEMINI_MODEL, "ollama_model": OLLAMA_MODEL,
            })
        if path in ("/", "/index.html"):
            f = WEB / "index.html"
            if not f.exists():
                return self._json({"error": "web/index.html yok; önce `py src/build_web.py`"}, 404)
            body = f.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return
        self._json({"error": "not found"}, 404)

    def do_POST(self):
        if not self._host_ok():
            return self._json({"error": "bad host"}, 403)
        if urlparse(self.path).path != "/api/generate":
            return self._json({"error": "not found"}, 404)
        # Başka bir siteden gelen istekleri reddet (yalnız kendi sayfamız)
        origin = self.headers.get("Origin")
        if origin and urlparse(origin).hostname not in ALLOWED_HOSTS:
            return self._json({"error": "bad origin"}, 403)
        try:
            n = int(self.headers.get("Content-Length") or 0)
            req = json.loads(self.rfile.read(n).decode("utf-8"))
            model = req["model"]
            prompt = str(req["prompt"])
            temperature = float(req.get("temperature", 0.7))
        except Exception:
            return self._json({"error": "bad request"}, 400)
        if model not in ("gemini", "ollama") or not prompt.strip() or len(prompt) > MAX_PROMPT_CHARS:
            return self._json({"error": "bad request"}, 400)
        temperature = min(max(temperature, 0.0), 1.5)

        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close")
        self.end_headers()

        def emit(obj):
            self.wfile.write((json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8"))
            self.wfile.flush()

        try:
            gen = stream_gemini if model == "gemini" else stream_ollama
            for piece in gen(prompt, temperature):
                emit({"t": piece})
            emit({"done": True})
        except (BrokenPipeError, ConnectionResetError):
            pass  # sayfa kapandı / istek iptal edildi
        except Exception as e:
            try:
                emit({"error": f"{type(e).__name__}: {str(e)[:300]}"})
            except Exception:
                pass


def main():
    ap = argparse.ArgumentParser(description="Önyargı Dedektörü web arayüzü sunucusu")
    ap.add_argument("--port", type=int, default=8765)
    args = ap.parse_args()
    if not (WEB / "index.html").exists():
        sys.exit("web/index.html yok. Önce: py src/build_web.py")
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    key = "var" if (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")) else "YOK (canlı Gemini kapalı)"
    print(f"Arayüz: http://127.0.0.1:{args.port}   |  Gemini anahtarı: {key}  |  Ollama: {'açık' if ollama_up() else 'kapalı'}")
    print("Durdurmak için Ctrl+C")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nkapatıldı")


if __name__ == "__main__":
    main()
