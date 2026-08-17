# slim — образ на базе Debian без лишнего: 130 МБ вместо ~1 ГБ у полного python
FROM python:3.12-slim

# Не писать .pyc-файлы и не буферизовать вывод —
# иначе логи приложения будут появляться в docker logs с задержкой
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Создаём непривилегированного пользователя: работать от root в контейнере нельзя
RUN useradd --create-home --shell /bin/bash notes

# Код копируем последним: он меняется чаще всего, и так кеш слоёв выше не сбрасывается
COPY app.py .

ENV NOTES_FILE=/data/notes.txt \
    PORT=8080

# Каталог для данных, который мы подключим томом
RUN mkdir -p /data && chown notes:notes /data

USER notes

EXPOSE 8080

# Docker сам будет проверять живость приложения по нашему эндпоинту из темы 1
HEALTHCHECK --interval=10s --timeout=2s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/healthz')"

# Форма списка обязательна: так процесс получит SIGTERM напрямую,
# без прослойки shell, и успеет корректно завершиться
CMD ["python", "app.py"]
