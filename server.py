#!/usr/bin/env python3
"""
Простой HTTP сервер для локального тестирования проекта crypto-advisor
Запуск: python server.py
"""

import http.server
import socketserver
import os
import sys
import webbrowser
from pathlib import Path

# Настройки
PORT = 8000
HOST = "localhost"

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Кастомный обработчик с правильными MIME типами"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.getcwd(), **kwargs)
    
    def end_headers(self):
        # Добавляем CORS заголовки для разработки
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def guess_type(self, path):
        """Правильно определяем MIME типы"""
        mimetype, encoding = super().guess_type(path)
        
        # Дополнительные MIME типы
        if path.endswith('.js'):
            return 'application/javascript'
        elif path.endswith('.css'):
            return 'text/css'
        elif path.endswith('.html'):
            return 'text/html'
        
        return mimetype

def main():
    """Запуск сервера"""
    
    # Проверяем, что файлы существуют
    required_files = ['index.html', 'style.css', 'app.js']
    missing_files = [f for f in required_files if not Path(f).exists()]
    
    if missing_files:
        print(f"❌ Ошибка: Отсутствуют файлы: {', '.join(missing_files)}")
        print("Убедитесь, что вы запускаете сервер из папки с проектом.")
        sys.exit(1)
    
    try:
        # Создаем сервер
        with socketserver.TCPServer((HOST, PORT), CustomHTTPRequestHandler) as httpd:
            print(f"🚀 Сервер запущен!")
            print(f"📍 Адрес: http://{HOST}:{PORT}")
            print(f"📁 Папка: {os.getcwd()}")
            print(f"🔗 Откройте в браузере: http://{HOST}:{PORT}")
            print("\n💡 Для остановки нажмите Ctrl+C")
            print("-" * 50)
            
            # Автоматически открываем браузер
            try:
                webbrowser.open(f'http://{HOST}:{PORT}')
                print("🌐 Браузер открыт автоматически")
            except:
                print("⚠️  Не удалось открыть браузер автоматически")
            
            print("-" * 50)
            
            # Запускаем сервер
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n\n👋 Сервер остановлен")
    except OSError as e:
        if e.errno == 98:  # Address already in use
            print(f"❌ Ошибка: Порт {PORT} уже используется")
            print(f"💡 Попробуйте другой порт: python server.py {PORT + 1}")
        else:
            print(f"❌ Ошибка запуска сервера: {e}")
    except Exception as e:
        print(f"❌ Неожиданная ошибка: {e}")

if __name__ == "__main__":
    # Проверяем аргументы командной строки для порта
    if len(sys.argv) > 1:
        try:
            PORT = int(sys.argv[1])
        except ValueError:
            print("❌ Неверный номер порта. Используется порт по умолчанию 8000")
    
    main()

