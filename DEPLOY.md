# 🚀 Быстрое развертывание Crypto Advisor

## ⚡ Самый быстрый способ (5 минут)

### 1. GitHub Pages (Рекомендуется)

```bash
# 1. Создайте репозиторий на GitHub
# 2. Загрузите файлы:
git init
git add .
git commit -m "Deploy crypto advisor"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/crypto-advisor.git
git push -u origin main

# 3. Включите GitHub Pages в Settings → Pages
# 4. Ваш сайт: https://YOUR_USERNAME.github.io/crypto-advisor/
```

### 2. Netlify (Drag & Drop)

1. Перейдите на [netlify.com](https://netlify.com)
2. Зарегистрируйтесь через GitHub
3. Перетащите папку проекта в область "Deploy manually"
4. Получите ссылку вида: `https://random-name-123.netlify.app`

### 3. Vercel (GitHub интеграция)

1. Перейдите на [vercel.com](https://vercel.com)
2. Импортируйте ваш GitHub репозиторий
3. Автоматическое развертывание
4. Получите ссылку вида: `https://crypto-advisor-abc123.vercel.app`

### 4. Firebase Hosting

```bash
# Установите Firebase CLI
npm install -g firebase-tools

# Инициализация
firebase init hosting

# Выберите папку с проектом
# Развертывание
firebase deploy
```

## 🖥️ Локальное тестирование

### Windows
```cmd
# Двойной клик на start-server.bat
# Или в командной строке:
python server.py
```

### Linux/Mac
```bash
# Сделайте исполняемым и запустите:
chmod +x start-server.sh
./start-server.sh

# Или напрямую:
python3 server.py
```

### Node.js (альтернатива)
```bash
npx serve .
```

## 🔗 Публичные ссылки для Perplexity AI

После развертывания у вас будет публичная ссылка вида:

- **GitHub Pages**: `https://yourusername.github.io/crypto-advisor/`
- **Netlify**: `https://random-name.netlify.app`
- **Vercel**: `https://crypto-advisor-abc.vercel.app`
- **Firebase**: `https://yourproject.web.app`

## 📋 Чек-лист для развертывания

- [ ] Все файлы загружены (`index.html`, `style.css`, `app.js`)
- [ ] Репозиторий публичный (для GitHub Pages)
- [ ] GitHub Pages включен в настройках
- [ ] Сайт открывается в браузере
- [ ] Все функции работают корректно
- [ ] Ссылка предоставлена Perplexity AI

## 🆘 Решение проблем

### GitHub Pages не работает
- Убедитесь, что репозиторий публичный
- Проверьте, что включен GitHub Pages в Settings → Pages
- Подождите 5-10 минут после включения

### Ошибка 404 на подстраницах
- Добавьте файл `404.html` с редиректом на главную
- Или используйте SPA режим в настройках хостинга

### CSS/JS не загружаются
- Проверьте пути к файлам в `index.html`
- Убедитесь, что все файлы загружены
- Проверьте консоль браузера на ошибки

## 💡 Дополнительные возможности

### Кастомный домен
- **GitHub Pages**: Settings → Pages → Custom domain
- **Netlify**: Domain settings → Add custom domain
- **Vercel**: Domains → Add domain

### HTTPS сертификат
Автоматически предоставляется всеми платформами

### CDN и кэширование
Настроено автоматически для статических файлов

