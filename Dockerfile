# ─────────────────────────────────────────────
# Dockerfile — ML Project Template
# ─────────────────────────────────────────────

FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements-prod.txt .
RUN pip install --no-cache-dir -r requirements-prod.txt

# Copy project source
COPY . .

# Default command — override with docker run or docker-compose
CMD ["python", "entrypoint/train.py", "--config", "config/prod.yaml"]
