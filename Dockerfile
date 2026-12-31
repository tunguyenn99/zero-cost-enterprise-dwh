FROM ghcr.io/astral-sh/uv:0.9.30 AS uv
FROM python:3.12-slim
WORKDIR /lab
COPY --from=uv /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project
COPY dwh/ dwh/
ENV PATH="/lab/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
USER 10001:10001
CMD ["python","-m","dwh.generator"]
