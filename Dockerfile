
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN mkdir -p /app/data

ENV DATA_DIR=/app/data
ENV PORT=5000

EXPOSE 5000

COPY tests ./tests
CMD ["python", "app.py"]
