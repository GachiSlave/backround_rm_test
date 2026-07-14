
# rmbg_fastapi — Сервис удаления фона

Небольшой проект на Python с веб‑сервисом для удаления фона с изображений. Сервис предназначен для локального использования и/или контейнеризации в Docker.

**Ключевые файлы:**
- `main.py`: входная точка / FastAPI приложение
- `requirements.txt`: зависимости Python
- `Dockerfile`: инструкция для сборки контейнера


**Требования:**
- Python 3.8+ (рекомендуется 3.14)
- `pip` для установки зависимостей
- Docker (опционально)

**Установка и запуск локально**

1. Создайте виртуальное окружение и активируйте его:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
.venv\Scripts\activate     # Windows (PowerShell)
```

2. Установите зависимости:

```bash
pip install -r requirements.txt
```

3. Запустите приложение (пример с Uvicorn):

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

После запуска API будет доступно по адресу `http://localhost:8000`. 

**Примеры запросов**

- Для обрезки фото
curl -X POST "http://localhost:7860/remove-background/" -F "file=@path/to/file.jpg" -F "model=u2net"

Можно также выбрать другую модель, например "model=birefnet-general"

- Для скачивания полученного фото
curl -X GET "http://localhost:7860/download/file.jpg"

- Для удаление фото из контейнера
curl -X GET "http://localhost:7860/delete"