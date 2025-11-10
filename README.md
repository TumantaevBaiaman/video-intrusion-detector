# Video Intrusion Detection (YOLO + DeepSORT)

Система для обнаружения проникновения людей в заданную запрещенную зону на видео.

## 📌 Функционал

- Детекция людей (YOLOv8)
- Трекинг и ID людей (DeepSORT)
- Проверка попадания в выделенную полигональную зону
- Сигнал тревоги **"ALARM!"**
- Автоматическое отключение тревоги через 3 секунды после выхода цели
- Отрисовка зоны и рамок вокруг людей
- Логирование
- Чистая модульная архитектура

## 🚀 Установка

### 1. Создать виртуальное окружение

```bash
python3 -m venv .venv
source .venv/bin/activate          # macOS/Linux
# .venv\Scripts\activate         # Windows
```

### 2. Устаноавка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Скачивание YOLO модели

```bash
mkdir -p models
curl -L https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8s.pt -o models/yolov8s.pt
```

### 4. Поместить тестовое видео

Поместите `test.mp4` → `data/`

## 🧭 Настройка зоны

Файл: `restricted_zones.json`

```json
[
  {
    "points": [
      [900, 450],
      [1120, 470],
      [1120, 800],
      [950, 720]
    ],
    "id": 1
  }
]
```

## ▶️ Запуск

```bash
python -m app.main
```