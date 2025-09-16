FROM python:3.9-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

# Instalar dependencias Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY server.py .

# Variables de entorno para Railway
ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=production

# Railway usa PORT variable
EXPOSE $PORT

# Comando de inicio
CMD ["python", "server.py"]