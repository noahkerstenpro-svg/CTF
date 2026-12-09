FROM python:3.12-slim
RUN apt-get update \
    && apt-get install -y --no-install-recommends chromium chromium-driver \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /app
RUN pip install --no-cache-dir selenium
COPY bot.py .
CMD ["python", "bot.py"]
