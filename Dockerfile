FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV GOOGLE_API_KEY=""
CMD ["uvicorn", "app.server:app", "--host", "0.0.0.0", "--port", "8000"]
