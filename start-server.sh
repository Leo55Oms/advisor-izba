#!/bin/bash

echo "========================================"
echo "  IZBA INVEST - Crypto Advisor Server"
echo "========================================"
echo

# Проверяем наличие Python
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "❌ Python не найден!"
        echo "💡 Установите Python с https://python.org"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

echo "✅ Python найден: $PYTHON_CMD"
echo "🚀 Запуск сервера..."
echo

# Делаем файл исполняемым
chmod +x "$0"

# Запускаем сервер
$PYTHON_CMD server.py

echo
echo "👋 Сервер остановлен"

