# Use slim Python base for small image size
FROM python:3.11-slim AS base

# Set working directory
WORKDIR /app

# Install system dependencies (if needed for pip builds)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies first (better cache)
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY . .

# Use non-root user for security
RUN useradd -m appuser
USER appuser

# Expose port
EXPOSE 8080

# Run with Gunicorn for production (instead of Flask dev server)
CMD ["gunicorn", "-b", "0.0.0.0:8080", "app:app"]
