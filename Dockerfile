FROM python:3.12.8-slim
WORKDIR /app
COPY pyproject.toml ./
COPY src ./src
COPY config ./config
COPY data ./data
RUN pip install --no-cache-dir .
ENV PYTHONPATH=/app/src
ENTRYPOINT ["python", "-m", "voiceguard.cli"]
