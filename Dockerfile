FROM python:3.12-slim

WORKDIR /app

COPY src/ ./src/
COPY data/ ./data/

RUN mkdir -p output

CMD ["python", "src/process_logs.py"]
