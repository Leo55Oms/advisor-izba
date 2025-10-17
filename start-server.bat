@echo off
echo ========================================
echo   IZBA INVEST - Crypto Advisor Server
echo ========================================
echo.

REM Проверяем наличие Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python не найден!
    echo 💡 Установите Python с https://python.org
    pause
    exit /b 1
)

echo ✅ Python найден
echo 🚀 Запуск сервера...
echo.

REM Запускаем сервер
python server.py

echo.
echo 👋 Нажмите любую клавишу для выхода...
pause >nul

