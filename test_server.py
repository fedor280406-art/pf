#!/usr/bin/env python3
"""
Простой тестовый веб-сервер для проверки
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import threading
import time
import os

class TestHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/test_index.html'
        
        # Создаём тестовую страницу если её нет
        if not os.path.exists('test_index.html'):
            with open('test_index.html', 'w') as f:
                f.write('''<!DOCTYPE html>
<html>
<head>
    <title>Test SEO Site</title>
    <style>
        body { font-family: Arial; padding: 20px; }
        .content { height: 2000px; background: linear-gradient(white, gray); }
    </style>
</head>
<body>
    <h1>🔬 Test Site for SEO Behavior Analysis</h1>
    <div class="content">
        <p>Scroll down for testing...</p>
        <button onclick="alert('Test button clicked!')">Test Button</button>
        <a href="/page2">Page 2</a>
    </div>
    <script>
        console.log('Test site loaded');
    </script>
</body>
</html>''')
        
        return SimpleHTTPRequestHandler.do_GET(self)

def run_server():
    server = HTTPServer(('localhost', 8000), TestHandler)
    print("🌐 Тестовый сервер запущен на http://localhost:8000")
    print("🛑 Для остановки нажмите Ctrl+C")
    server.serve_forever()

if __name__ == "__main__":
    print("Запуск тестового сервера...")
    run_server()
