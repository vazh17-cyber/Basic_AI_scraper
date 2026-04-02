FROM python:3.12-slim

WORKDIR /app

# System deps (lxml + general stability)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    libxml2-dev \
    libxslt1-dev \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . ./src

EXPOSE 8501

# Configurar variables de entorno para que Selenium encuentre el driver
ENV CHROME_BIN=/usr/bin/chromium
ENV CHROMEDRIVER=/usr/bin/chromedriver
ENV OLLAMA_BASE_URL=http://localhost:11434

CMD ["streamlit", "run", "./src/app.py", "--server.address=0.0.0.0", "--server.port=8501"]