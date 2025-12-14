FROM python:3.13-slim AS builder
WORKDIR /app
COPY src/ .
RUN pip install --no-cache-dir -r requirements.txt

FROM python:3.13-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.13/site-packages/ /usr/local/lib/python3.13/site-packages/
COPY --from=builder /app /app
RUN useradd -m fastapiuser
USER fastapiuser
CMD ["python", "-m", "uvicorn", "main:app", "--reload", "--port", "8080", "--host", "0.0.0.0"]
