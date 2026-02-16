FROM python:3.11-slim
WORKDIR /app
ENV PYTHONPATH=/app
COPY pyproject.toml ./
COPY shared/ ./shared/
COPY contracts/ ./contracts/
COPY services/sim_exchange/ ./services/sim_exchange/
RUN pip install --no-cache-dir -e . python-dotenv uvicorn
EXPOSE 8000
CMD ["uvicorn", "services.sim_exchange.app:app", "--host", "0.0.0.0", "--port", "8000"]
