# Official slim Python image (multi-arch, works on Apple Silicon)
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# All following relative paths are relative to /app
WORKDIR /app

# Copy only what the pipeline needs
COPY src/ ./src/
COPY data/ ./data/

# Output folder; at runtime it is replaced by a bind mount from the host
RUN mkdir -p /app/output

CMD ["python", "src/process_logs.py"]
