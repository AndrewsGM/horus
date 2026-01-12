FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libsqlite3-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# NOTE: Since this is a Windows monitoring app, 
# Docker is used for build and unit testing.
# Monitoring real UI requires native Windows.

CMD ["python", "main.py"]
