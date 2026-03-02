# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy bot files
COPY bot.py .
COPY instagram_handler.py .
COPY youtube_handler.py .
COPY tracker.py .

# Create volume mount points for credentials and data
VOLUME ["/app/credentials", "/app/data"]

# Environment variables
ENV INSTAGRAM_USERNAME=""
ENV YOUTUBE_CREDENTIALS="/app/credentials/client_secret.json"

# Run the bot
CMD ["python", "bot.py"]
