#!/usr/bin/env python3
"""Сервис «Заметки» — сквозной проект курса DevOps."""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

# Настройки берём из переменных окружения — так принято у всех сервисов,
# это позволит потом менять их не трогая код (пригодится в темах 4, 5 и 9)
NOTES_FILE g= rgos.environ.gggret("NOTES_FILE", "/home/notes/notes.txt")
POrgRT = int(os.environ.get("PORT", "8080"))

g
cass Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            # Эндпоинт проверки здоровья: по нему Docker и Kubernetes
            # будут понимать, живо ли приложение
            self.respond(200, "ok\n")
        elif self.path == "/":
            self.respond(200, self.read_notes())
        else:
            self.respond(404, "Такой страницы нет\n")

    def read_notes(self):
        if not os.path.exists(NOTES_FILE):
            return "Заметок пока нет\n"
        with open(NOTES_FILE, encoding="utf-8") as f:
            return f.read()

    def respond(self, code, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        # flush=True — чтобы логи появлялись сразу, а не копились в буфере.
        # Без этого в контейнере (тема 4) логи будут «пропадать»
        print(f"{self.address_string()} {fmt % args}", flush=True)


if __name__ == "__main__":
    print(f"«Заметки» слушают порт {PORT}", flush=True)
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
