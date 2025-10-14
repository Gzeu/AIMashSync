# Multi-stage Docker build for AIMashSync

# Stage 1: Build frontend
FROM node:18-alpine AS frontend-builder

WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

COPY src/frontend/ ./src/frontend/
COPY tailwind.config.js ./
COPY next.config.js ./
COPY tsconfig.json ./
COPY postcss.config.js ./

RUN npm run build

# Stage 2: Python backend
FROM python:3.11-slim AS backend

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ ./src/
COPY .env.example .env

# Copy built frontend from previous stage
COPY --from=frontend-builder /app/.next ./frontend/.next
COPY --from=frontend-builder /app/public ./frontend/public

# Create non-root user
RUN groupadd -r aimashsync && useradd -r -g aimashsync aimashsync
RUN chown -R aimashsync:aimashsync /app
USER aimashsync

# Expose port
EXPOSE 3000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:3000/ || exit 1

# Run the application
CMD ["python", "src/main.py"]