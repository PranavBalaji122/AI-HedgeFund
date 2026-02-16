FROM python:3.11-slim
WORKDIR /app
ENV PYTHONPATH=/app
COPY pyproject.toml ./
COPY shared/ ./shared/
COPY contracts/ ./contracts/
COPY services/features/ ./services/features/
RUN pip install --no-cache-dir -e . snowflake-connector-python python-dotenv uvicorn
EXPOSE 8000
CMD ["uvicorn", "services.features.app:app", "--host", "0.0.0.0", "--port", "8000"]
