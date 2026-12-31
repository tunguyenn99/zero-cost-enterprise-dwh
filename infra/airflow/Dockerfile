FROM apache/airflow:2.10.5-python3.11
USER root
RUN apt-get update && apt-get install -y --no-install-recommends openjdk-17-jre-headless && rm -rf /var/lib/apt/lists/*
USER airflow
RUN pip install --no-cache-dir pyspark==3.5.5 pymysql cryptography apache-airflow==2.10.5
RUN pip install --no-cache-dir pymysql==1.2.4 && python -m pip check
# dbt needs its own environment. Its dependencies conflict with Airflow's.
USER root
RUN install -d -o airflow /opt/dbt
USER airflow
RUN python -m venv /opt/dbt && /opt/dbt/bin/pip install --no-cache-dir dbt-core==1.12.8 dbt-doris==1.0.0
