FROM python:3.11-slim AS build
# pydoris compiles mysqlclient. The compiler stays in this stage.
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev pkg-config default-libmysqlclient-dev
COPY requirements.txt /
RUN python -m venv /opt/omd && /opt/omd/bin/pip install --no-cache-dir --require-hashes -r /requirements.txt

FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends libmariadb3
COPY --from=build /opt/omd /opt/omd
WORKDIR /lab
COPY run.sh preflight.py doris.yaml dbt.yaml ./
ENV PATH="/opt/omd/bin:$PATH" HOME=/tmp PYTHONDONTWRITEBYTECODE=1
USER 10001:10001
ENTRYPOINT ["sh", "/lab/run.sh"]
