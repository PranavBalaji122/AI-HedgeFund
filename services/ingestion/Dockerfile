FROM python:3.11-slim
WORKDIR /app
ENV PYTHONPATH=/app
COPY pyproject.toml ./
COPY shared/ ./shared/
COPY contracts/ ./contracts/
COPY services/ingestion/ ./services/ingestion/
RUN pip install --no-cache-dir -e . snowflake-connector-python python-dotenv
CMD ["python", "-m", "services.ingestion.run_once"]
