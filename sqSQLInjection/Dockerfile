# Dockerfile for CyberVault: The Broken Archive
# Isolated, production-hardened CTF container environment

FROM python:3.11-slim

# Prevent python from buffering stdout/stderr and writing .pyc files
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=5000 \
    HOST=0.0.0.0

WORKDIR /home/ctfuser/app

# Install system dependencies (curl for container health checks)
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

# Create dedicated non-root user and group
RUN groupadd -g 10001 ctfgroup && \
    useradd -u 10001 -g ctfgroup -s /bin/bash -m ctfuser

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app/ ./app/
COPY wsgi.py run.py pytest.ini .env.example ./

# Create data directory with appropriate ownership
RUN mkdir -p data && chown -R ctfuser:ctfgroup /home/ctfuser/app

# Switch to non-root user
USER ctfuser

# Expose challenge port
EXPOSE 5000

# Container healthcheck testing /api/health
HEALTHCHECK --interval=15s --timeout=4s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:5000/api/health || exit 1

# Launch production WSGI server with multi-worker threads for 100+ concurrent participant capacity
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--threads", "4", "--worker-class", "gthread", "--timeout", "30", "--access-logfile", "-", "wsgi:app"]
