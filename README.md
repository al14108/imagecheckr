# ImageCheckr: Scan Docker Images via API

Простой, готовый к использованию веб-сервис для сканирования Docker-образов на уязвимости. Просто запустите контейнер и отправляйте API-запросы.

## Описание

ImageCheckr — это REST API сервис, который использует [Trivy](https://github.com/aquasecurity/trivy) для сканирования Docker-образов на уязвимости. Сервис упакован в Docker-контейнер и готов к немедленному использованию.

## Публикация на Docker Hub

Образ доступен на Docker Hub:

```bash
docker pull al14108/imagecheckr
```

## Быстрый старт

Запустите сервис одной командой:

```bash
docker run -d -p 8000:80 --name imagecheckr al14108/imagecheckr
```

Сервис будет доступен по адресу `http://localhost:8000`

## Использование API

### Проверка работоспособности

```bash
curl http://localhost:8000/
```

### Сканирование Docker-образа

Отправьте POST-запрос на эндпоинт `/scan` с именем образа:

```bash
curl -X POST "http://localhost:8000/scan" \
  -H "Content-Type: application/json" \
  -d '{"image_name": "python:3.10-slim-buster"}'
```

### Примеры запросов

**Сканирование Alpine Linux:**
```bash
curl -X POST "http://localhost:8000/scan" \
  -H "Content-Type: application/json" \
  -d '{"image_name": "alpine:3.14"}'
```

**Сканирование Nginx:**
```bash
curl -X POST "http://localhost:8000/scan" \
  -H "Content-Type: application/json" \
  -d '{"image_name": "nginx:latest"}'
```

### Формат ответа

API возвращает JSON-отчет от Trivy, содержащий:
- Список найденных уязвимостей
- Уровни серьезности (CRITICAL, HIGH, MEDIUM, LOW)
- CVE идентификаторы
- Описания уязвимостей
- Рекомендации по исправлению

Пример структуры ответа:
```json
{
  "status": "success",
  "image": "alpine:3.14",
  "scan_result": {
    "Results": [
      {
        "Target": "alpine:3.14",
        "Vulnerabilities": [...]
      }
    ]
  }
}
```

### Коды ответов

- **200** — Успешное сканирование
- **400** — Неверный запрос (отсутствует image_name)
- **404** — Docker-образ не найден
- **500** — Ошибка сканирования или внутренняя ошибка сервера
- **504** — Таймаут сканирования (превышено 5 минут)

## Локальная сборка (для разработчиков)

### Требования

- Docker
- Git (опционально)

### Сборка образа

1. Клонируйте репозиторий или создайте файлы локально:

```bash
mkdir imagecheckr
cd imagecheckr
# Создайте файлы main.py и Dockerfile
```

2. Соберите Docker-образ:

```bash
docker build -t al14108/imagecheckr .
```

3. Запустите контейнер:

```bash
docker run -d -p 8000:80 --name imagecheckr al14108/imagecheckr
```

### Разработка

Для локальной разработки без Docker:

1. Установите зависимости:
```bash
pip install fastapi uvicorn
```

2. Установите Trivy (см. [официальную документацию](https://aquasecurity.github.io/trivy/latest/getting-started/installation/))

3. Запустите сервер:
```bash
uvicorn main:app --reload --port 8000
```

## Публикация на Docker Hub

```bash
docker login
docker tag al14108/imagecheckr al14108/imagecheckr:latest
docker push al14108/imagecheckr:latest
```

## Технические детали

- **Язык:** Python 3.9
- **Фреймворк:** FastAPI
- **Сканер:** Trivy
- **Порт:** 80 (внутри контейнера)
- **Таймаут сканирования:** 300 секунд (5 минут)

## Автор

**Aleksandr Nikolsky**

- GitHub: [github.com/al14108](https://github.com/al14108)
- Docker Hub: [hub.docker.com/r/al14108](https://hub.docker.com/r/al14108)

## Лицензия

MIT License

## Поддержка

Если у вас возникли проблемы или вопросы, пожалуйста, создайте issue на GitHub.
