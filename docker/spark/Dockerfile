FROM apache/spark:3.5.8-scala2.12-java17-python3-ubuntu

USER root

RUN mkdir -p /home/spark/.ivy2 \
    && chown -R spark:spark /home/spark

ENV HOME=/home/spark

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV HOME=/home/spark
ENV PYTHONPATH=/app

USER spark

CMD ["/opt/spark/bin/spark-submit","--conf","spark.jars.ivy=/tmp/.ivy2","--packages","org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1","app/spark/streaming_job.py"]