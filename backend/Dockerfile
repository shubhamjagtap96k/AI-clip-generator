# ==============================================================================
# SHORTIFY AI - BACKEND & VIDEO PROCESSING WORKER DOCKERFILE
# Includes FFmpeg with libass, fonts (Montserrat, Impact, Oswald), and GPU support
# ==============================================================================

FROM python:3.10-slim-bullseye

# Prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Install system dependencies, FFmpeg, fonts, and build tools
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    libsm6 \
    libxext6 \
    libass-dev \
    fonts-montserrat \
    fonts-dejavu-core \
    fontconfig \
    build-essential \
    curl \
    git \
    && fc-cache -f -v \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies
COPY backend/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r /app/requirements.txt

# Copy backend codebase
COPY backend /app/backend
COPY .env.example /app/.env

# Create media directories
RUN mkdir -p /app/storage /app/temp_media

EXPOSE 8000

# Default command: launch FastAPI server with Uvicorn
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
