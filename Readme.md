# Streaming Email Pipeline

## Overview

This project demonstrates a real-time event-driven architecture using Kafka, Spark Structured Streaming, Parquet, and SMTP email notifications.

When a user account is created, an event is published to Kafka. Spark consumes the event and fans it out into multiple downstream actions:

1. Store the event in Parquet for analytics and auditing.
2. Publish an email notification event to a separate Kafka topic.
3. A dedicated email consumer reads the email event and sends a welcome email through Gmail SMTP.

This architecture follows the Fan-Out Pattern where a single event triggers multiple independent downstream processes.

---

# Architecture

```text
                    +------------------+
                    | Account Service  |
                    +--------+---------+
                             |
                             |
                             v
                    Kafka Topic
                     user-events
                             |
                             |
                  +----------+----------+
                  |                     |
                  | Spark Structured    |
                  | Streaming           |
                  +----------+----------+
                             |
           +----------------+----------------+
           |                                 |
           |                                 |
           v                                 v

   Parquet Storage                 Kafka Topic
 data/account_events               email-events
                                           |
                                           |
                                           v
                                 Email Consumer
                                           |
                                           |
                                           v
                                   Gmail SMTP
                                           |
                                           |
                                           v
                                    End User
```

---

# Fan-Out Architecture

A single event produces multiple downstream actions.

Example Event:

```json
{
  "event_type": "ACCOUNT_CREATED",
  "user_id": 212,
  "name": "Anurag Dubey",
  "email": "anurag.dubey@gammaedge.io"
}
```

Results:

1. Stored as Parquet.
2. Published to email-events Kafka topic.
3. Welcome email sent to the user.

---

# Tech Stack

* Python 3.12
* Apache Kafka
* Apache Spark 3.5.1
* PySpark
* Docker Compose
* Gmail SMTP
* Parquet

---

# Project Structure

```text
streaming-email-pipeline/
│
├── producer/
│   └── producer.py
│
├── spark/
│   ├── streaming_job.py
│   └── schema/
│
├── consumer/
│   ├── email_consumer.py
│   └── email_sender.py
│
├── data/
│   └── account_events/
│
├── checkpoints/
│   ├── account_events/
│   └── email_events/
│
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# Setup

## Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Start Kafka Infrastructure

Start Kafka and Zookeeper.

```bash
docker compose up -d
```

Verify containers:

```bash
docker ps
```

Expected containers:

```text
kafka
zookeeper
```

---

# Start Spark Streaming Job

Run Spark with Kafka connector.

```bash
spark-submit \
--packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1 \
app/spark/streaming_job.py
```

This job:

* Reads from user-events
* Writes Parquet files
* Publishes email events to email-events

---

# Start Email Consumer

Open a new terminal.

```bash
python consumer/email_consumer.py
```

This service:

* Reads from email-events
* Sends emails through Gmail SMTP

Recommended Kafka consumer configuration:

```python
group_id="email-service"
auto_offset_reset="latest"
enable_auto_commit=True
```

This prevents duplicate emails after consumer restarts.

---

# Produce Test Events

Open another terminal.

```bash
python producer/producer.py
```

Example Event:

```json
{
  "event_type": "ACCOUNT_CREATED",
  "user_id": 212,
  "name": "Anurag Dubey",
  "email": "anurag.dubey@gammaedge.io"
}
```

---

# Data Flow

```text
Producer
   |
   v
user-events
   |
   v
Spark Structured Streaming
   |
   +--------------------+
   |                    |
   v                    v
Parquet          email-events
Storage                |
                        v
                Email Consumer
                        |
                        v
                   Gmail SMTP
                        |
                        v
                    User Inbox
```

---

# Verify Parquet Output

Launch PySpark:

```bash
pyspark
```

Read stored events:

```python
df = spark.read.parquet("data/account_events")
df.show(truncate=False)
```

---

# Checkpointing

Spark checkpoints are stored in:

```text
checkpoints/account_events
checkpoints/email_events
```

Benefits:

* Prevents reprocessing data
* Recovers from failures
* Maintains Kafka offsets

Do not delete checkpoints unless you intentionally want to replay data.

---

# Common Commands

Start Infrastructure

```bash
docker compose up -d
```

Check Containers

```bash
docker ps
```

Run Spark Pipeline

```bash
spark-submit \
--packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1 \
spark/streaming_job.py
```

Run Email Consumer

```bash
python consumer/email_consumer.py
```

Run Producer

```bash
python producer/producer.py
```

Stop Infrastructure

```bash
docker compose down
```

---

# Future Enhancements

* Dead Letter Queue (DLQ)
* Retry mechanism for failed emails
* Multiple email templates
* Monitoring with Prometheus and Grafana
* Airflow orchestration
* Schema Registry integration
* Data warehouse integration
* Real-time analytics dashboard
* Cloud deployment (AWS/GCP/Azure)

---

# Key Concepts Demonstrated

* Event-Driven Architecture
* Fan-Out Pattern
* Kafka Messaging
* Spark Structured Streaming
* Stream Processing
* Checkpointing
* Parquet Storage
* SMTP Integration
* Consumer Groups
* Fault Tolerance
* Near Real-Time Data Processing
