FROM apache/airflow:3.1.3-python3.11

USER root

# -----------------------------
# Install system dependencies
# -----------------------------
RUN apt-get update -q && \
    apt-get install -y \
        wget unzip xvfb libxi6 libgconf-2-4 curl gnupg2 \
        fonts-liberation libatk1.0-0 libatk-bridge2.0-0 \
        libcups2 libx11-6 libxss1 libasound2 libgbm1 \
        libcairo2 libpango1.0-0 \
        ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# -----------------------------
# Add Google Chrome repo and install Chrome
# -----------------------------
RUN wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | apt-key add - && \
    sh -c 'echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google-chrome.list' && \
    apt-get update -q && \
    apt-get install -y google-chrome-stable && \
    rm -rf /var/lib/apt/lists/*

# -----------------------------
# Install ChromeDriver matching Chrome version
# -----------------------------
RUN CHROME_VERSION=$(google-chrome --version | awk '{print $3}') && \
    echo "Chrome version: $CHROME_VERSION" && \
    echo "Downloading ChromeDriver..." && \
    wget -q -O /tmp/chromedriver.zip "https://storage.googleapis.com/chrome-for-testing-public/$CHROME_VERSION/linux64/chromedriver-linux64.zip" && \
    unzip -o /tmp/chromedriver.zip -d /tmp/ && \
    mv /tmp/chromedriver-linux64/chromedriver /usr/local/bin/chromedriver && \
    chmod +x /usr/local/bin/chromedriver && \
    rm -rf /tmp/chromedriver.zip /tmp/chromedriver-linux64 && \
    echo "ChromeDriver installed:" && \
    /usr/local/bin/chromedriver --version

# -----------------------------
# Копируем requirements.txt
# -----------------------------
COPY requirements.txt /tmp/requirements.txt

# -----------------------------
# Переключаемся на airflow и устанавливаем зависимости
# -----------------------------
USER airflow

# Устанавливаем Python зависимости
RUN pip install --no-cache-dir -r /tmp/requirements.txt