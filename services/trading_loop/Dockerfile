FROM python:3.11-slim
WORKDIR /app
ENV PYTHONPATH=/app
COPY pyproject.toml ./
COPY shared/ ./shared/
COPY contracts/ ./contracts/
COPY services/trading_loop/ ./services/trading_loop/
RUN pip install --no-cache-dir -e . snowflake-connector-python python-dotenv httpx
CMD ["python", "-m", "services.trading_loop.run_loop"]
