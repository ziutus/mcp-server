# syntax=docker/dockerfile:1

# Minimal image for running the FastMCP server over HTTP transport
FROM python:3.13-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Install system dependencies (if any are needed later). Keeping minimal for now.
RUN apt-get update -y \
    && apt-get install -y --no-install-recommends \
       ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy only the files we actually need
COPY pyproject.toml ./

# Install runtime Python dependencies. We install fastmcp directly
# to avoid needing to build a wheel for this tiny project.
RUN python -m pip install --upgrade pip \
    && python -m pip install "fastmcp>=2.0,<3.0"

# Create a non-root user
RUN useradd -m appuser \
    && chown -R appuser:appuser /app

USER appuser

COPY main.py project_info.md ./

# Expose the HTTP port used by FastMCP transport
EXPOSE 8000

# Default command: run the MCP server over HTTP transport
CMD ["python", "main.py"]
