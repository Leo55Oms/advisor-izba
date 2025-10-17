# IZBA INVEST - Крипто-Советник

Современный веб-интерфейс для алгоритмической торговли криптовалютами с AI-анализом рынка.

## 🚀 Быстрый старт

### Вариант 1: GitHub Pages (Автоматическое развертывание)

1. **Создайте репозиторий на GitHub:**
   - Перейдите на [github.com](https://github.com)
   - Нажмите "New repository"
   - Назовите репозиторий (например, `crypto-advisor`)
   - Выберите "Public" (для бесплатного GitHub Pages)
   - Нажмите "Create repository"

2. **Загрузите файлы:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/crypto-advisor.git
   git push -u origin main
   ```

3. **Включите GitHub Pages:**
   - Перейдите в Settings → Pages
   - Source: Deploy from a branch
   - Branch: main / (root)
   - Нажмите Save

4. **Ваш сайт будет доступен по адресу:**
   ```
   https://YOUR_USERNAME.github.io/crypto-advisor/
   ```

### Вариант 2: Netlify (Drag & Drop)

1. Перейдите на [netlify.com](https://netlify.com)
2. Зарегистрируйтесь (можно через GitHub)
3. Перетащите папку с файлами в область "Deploy manually"
4. Получите публичную ссылку

### Вариант 3: Vercel

1. Перейдите на [vercel.com](https://vercel.com)
2. Импортируйте репозиторий GitHub
3. Автоматическое развертывание

### Вариант 4: Локальный сервер

Для тестирования на локальной машине:

```bash
# Python 3
python -m http.server 8000

# Node.js (если установлен)
npx serve .

# PHP
php -S localhost:8000
```

Затем откройте: `http://localhost:8000`

## 📁 Структура проекта

```
crypto-advisor/
├── index.html          # Главная страница
├── style.css           # Стили
├── app.js              # JavaScript логика
└── README.md           # Документация
```

## 🎯 Особенности

- **AI Market Scanner** - Анализ рынка в реальном времени
- **Multi-timeframe Analysis** - Анализ по нескольким таймфреймам
- **Risk Management** - Управление рисками с калькулятором Келли
- **Trading Psychology** - Отслеживание психологического состояния
- **Advanced Order Types** - Продвинутые типы ордеров
- **Portfolio Analytics** - Расширенная аналитика портфеля

## 🔧 Технологии

- HTML5
- CSS3 (Custom Properties, Grid, Flexbox)
- Vanilla JavaScript
- Font Awesome Icons
- Google Fonts

## 📱 Адаптивность

Интерфейс полностью адаптивен и работает на:
- Desktop (1200px+)
- Tablet (768px - 1199px)
- Mobile (до 767px)

## 🎨 Темы

Поддерживает автоматическое переключение тем:
- Light Mode (по умолчанию)
- Dark Mode (автоматически по системным настройкам)

## 📞 Поддержка

Если у вас возникли вопросы по развертыванию, создайте Issue в репозитории.

---

**Примечание:** Этот проект предназначен для демонстрации UI/UX дизайна. Для реальной торговли требуется подключение к биржевым API и дополнительная серверная логика.

