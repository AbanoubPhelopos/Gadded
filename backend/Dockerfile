FROM python:3.12-slim AS runtime
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 GADDED_DATA_DIR=/app/data GADDED_ARTIFACT_DIR=/home/gadded/artifacts
# WeasyPrint needs Pango and a font; DejaVu covers Latin and Arabic project names.
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz-subset0 fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*
COPY backend/requirements/runtime.txt ./requirements-runtime.txt
RUN pip install --no-cache-dir -r requirements-runtime.txt
COPY backend/pyproject.toml ./backend/pyproject.toml
COPY backend/requirements ./backend/requirements
COPY backend/src ./backend/src
RUN pip install --no-cache-dir --no-deps ./backend
COPY data ./data
RUN useradd --create-home gadded
USER gadded
RUN mkdir -p /home/gadded/artifacts
HEALTHCHECK --interval=10s --timeout=5s --retries=5 --start-period=15s \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/api/health')"]
EXPOSE 8000
CMD ["uvicorn", "gadded.main:app", "--host", "0.0.0.0", "--port", "8000"]

FROM runtime AS test
USER root
RUN pip install --no-cache-dir pytest httpx matplotlib python-dotenv nbclient ipykernel
COPY backend/tests ./backend/tests
COPY gadded.ipynb ./gadded.ipynb
WORKDIR /app/backend
USER gadded
CMD ["pytest", "-q", "-p", "no:cacheprovider", "-m", "not live"]

FROM runtime AS production
