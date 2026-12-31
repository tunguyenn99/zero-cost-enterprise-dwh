FROM apache/airflow:2.10.5-python3.11
USER root
RUN apt-get update && apt-get install -y --no-install-recommends openjdk-17-jre-headless && rm -rf /var/lib/apt/lists/*
USER airflow
RUN pip install --no-cache-dir pyspark==3.5.5 pymysql cryptography apache-airflow==2.10.5
RUN pip install --no-cache-dir pymysql==1.2.4 && python -m pip check
