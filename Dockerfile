FROM astral/uv:0.14-python3.14-trixie-slim AS build
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy
WORKDIR /srv
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev

FROM python:3.14-slim-trixie
ENV PATH="/srv/.venv/bin:$PATH" PYTHONUNBUFFERED=1
WORKDIR /srv
COPY --from=build /srv/.venv .venv
COPY app app
USER 1000:1000
EXPOSE 8000
HEALTHCHECK CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)"]
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
