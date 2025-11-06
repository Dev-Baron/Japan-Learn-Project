# Japan Learn Project  🇯🇵

- **Telegram бот c API для изучения японского языка через реальные примеры и фразы.**

## Функции

- **📖 Случайные предложения с переводом**
- **🎯 Случайные слова с переводом**
- **🎮 Игровой режим для запоминания слов**
- **📊 Профиль пользователя и таблица лидеров**

---

## Установка

## 1. Клонируйте репозиторий:
```bash
$ git clone https://github.com/yourusername/Japan-Learn-Project.git
$ cd Japan-Learn-Project
```


## 2. Установите зависимости:
```bash
$ pip install -r requirements.txt
```

## 3. Отредактируйте файл .env:
```bash
$ BOT_TOKEN="ВАШ ТОКЕН БОТА"
```

## 4. Запустите Бота:
```bash
$ chmod +x start.sh
$ ./start.sh
```
---

## Структура проекта:
```
Japan-Learn-Project
├── api
│   └── app.py
├── bot
│   ├── database
│   │   └── db.py
│   ├── handlers
│   │   └── user_handlers.py
│   ├── keyboards
│   │   └── user_kb.py
│   ├── states
│   │   └── user_states.py
│   └── utils
│       ├── api_client.py
│       ├── phrase.py
│       └── word.py
├── config.py
├── main.py
├── README.md
├── requirements.txt
├── start.sh
└── words
    ├── JapanWords.json
    └── list.json
```

---

## _> Сделано с любовью 💝