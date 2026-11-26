FROM apache/airflow:2.9.2

# Ordem exata do projeto Medalhão
COPY requirements.txt /requirements.txt
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r /requirements.txt

USER root
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    openjdk-17-jdk \
    git \
    procps \
    && apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Fix de PATH para evitar o erro de 'command not found' no entrypoint
ENV PATH="/home/airflow/.local/bin:${PATH}"
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

USER airflow
