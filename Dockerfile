# ==============================================================================
# Multi-stage Dockerfile for Online Auction Application
# Authors: Valiyev Jahongir, Xaitqulov Baxtiyor
# Course: DevOps Basics
# ==============================================================================

# ----------------- STAGE 1: Builder Stage -----------------
FROM python:3.11-slim AS builder

WORKDIR /build

# Install build dependencies if needed for C extensions (e.g. psycopg2)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Build wheels in /build/wheels to avoid recompilation in final image
RUN pip install --no-cache-dir --upgrade pip && \
    pip wheel --no-cache-dir --no-deps --wheel-dir /build/wheels -r requirements.txt


# ----------------- STAGE 2: Production Final Image -----------------
FROM python:3.11-slim AS runner

WORKDIR /app

# Install runtime dependencies (libpq for postgres, curl for docker healthcheck)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create dedicated non-root user for security best practice
RUN groupadd -r appgroup && useradd -r -g appgroup -s /bin/false appuser

# Install pre-built wheels from builder stage
COPY --from=builder /build/wheels /wheels
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir /wheels/* && \
    rm -rf /wheels

# Copy application source code
COPY ./app ./app

# Set appropriate ownership for security
RUN chown -R appuser:appgroup /app

# Switch to non-privileged user
USER appuser

# Environment configurations
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000 \
    HOST=0.0.0.0

EXPOSE 8000

# Docker Container Health Check
HEALTHCHECK --interval=20s --timeout=5s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:${PORT:-8000}/api/health || exit 1

# Start FastAPI server using Uvicorn (supports Render dynamic $PORT)
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
