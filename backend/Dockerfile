# Dockerfile for AppointmentBooker AI
# Multi-stage build for production

# =============================================================================
# Base stage
# =============================================================================
FROM python:3.12-slim as base

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# =============================================================================
# Development stage
# =============================================================================
FROM base as development

# Copy dependency manifests
COPY pyproject.toml ./

# Install dependencies
RUN uv sync --frozen --dev

# Copy source code
COPY appointmentbooker /appointmentbooker

# Run development server
CMD ["uvicorn", "appointmentbooker:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# =============================================================================
# Production stage
# =============================================================================
FROM base as production

# Copy dependency manifests
COPY pyproject.toml ./

# Install dependencies (exclude dev)
RUN uv sync --frozen --no-dev

# Copy source code
COPY appointmentbooker /appointmentbooker

# Create non-root user
RUN useradd --create-home --shell /bin/bash appuser
USER appuser
WORKDIR /home/appuser

# Expose port
EXPOSE 8000

# Run with gunicorn
CMD ["gunicorn", "appointmentbooker:app", "--workers", "4", "--worker-class", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]