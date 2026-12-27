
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
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 CMD ["python", "-c", "import socket; s=socket.create_connection(('127.0.0.1',5000),timeout=3); s.close()"]
