# Streaming Email Pipeline - Complete Theory and Data Flow

## Business Problem

Suppose users register on a website.

Every time a user registers, the business wants to:

1. Store the user event for analytics.
2. Send a welcome email.
3. Potentially trigger future actions such as:

   * CRM updates
   * Fraud checks
   * Audit logging
   * Notifications

If the application directly performs all these tasks synchronously:

User Registration
|
+--> Database Insert
+--> Send Email
+--> Update CRM
+--> Analytics

The registration request becomes slow and tightly coupled.

If email service fails, user registration may fail.

This architecture does not scale.

---

# Solution: Event-Driven Architecture

Instead of doing everything immediately:

User Registration
|
v
Publish Event
|
v
Kafka

The application only emits an event.

Everything else becomes independent.

---

# Step 1: Producer

Producer represents the application.

It publishes:

{
"event_type": "ACCOUNT_CREATED",
"user_id": 212,
"name": "Anurag Dubey",
"email": "[anurag.dubey@gammaedge.io](mailto:anurag.dubey@gammaedge.io)"
}

to Kafka topic:

user-events

Producer does not know:

* Who sends emails
* Who stores analytics
* Who consumes data

It only knows:

"I produced an account creation event."

This is called loose coupling.

---

# Why Kafka?

Kafka acts as an event backbone.

Without Kafka:

Application --> Email Service

If email service is down:

Application fails.

With Kafka:

Application --> Kafka

Kafka stores the event.

Consumers can process later.

Benefits:

* Durability
* Scalability
* Decoupling
* Replayability

---

# Step 2: Kafka Topic

Topic:

user-events

Think of it as an immutable event log.

Offset 0 -> Event 1
Offset 1 -> Event 2
Offset 2 -> Event 3

Kafka never modifies old events.

New events are appended.

This makes replay possible.

---

# Step 3: Spark Structured Streaming

Spark subscribes to:

user-events

Spark becomes the stream processing layer.

Its responsibilities:

1. Read events
2. Validate schema
3. Filter bad data
4. Enrich data
5. Fan out results

Spark is not storing business data.

Spark is processing event streams.

---

# Schema Enforcement

Raw Kafka data:

{
"event_type": "ACCOUNT_CREATED",
"user_id": 212,
"name": "Anurag",
"email": "[abc@test.com](mailto:abc@test.com)"
}

Schema:

event_type STRING
user_id LONG
name STRING
email STRING

Why?

Without schema:

user_id = "abc"

could break downstream systems.

Schema enforcement guarantees data quality.

This is a very common production requirement.

---

# Data Validation

Spark checks:

user_id IS NOT NULL

email IS NOT NULL

Why?

Bad data should not enter downstream systems.

Otherwise:

Email Service may fail.

Analytics may become corrupted.

Data quality should be enforced as early as possible.

---

# Data Enrichment

Spark adds:

processed_at

Example:

{
"event_type": "ACCOUNT_CREATED",
"user_id": 212,
"email": "...",
"processed_at": "2026-06-17T15:40:00"
}

Why?

Operational metadata.

Allows:

* Auditing
* Debugging
* SLA tracking
* Latency analysis

Production pipelines almost always enrich data.

---

# Fan-Out Pattern

This is the most important concept.

One event becomes multiple outputs.

Input:

ACCOUNT_CREATED

Output 1:
Store in Parquet

Output 2:
Send Email

Architecture:

```
           +--> Parquet
           |
```

ACCOUNT_CREATED
|
+--> Email Event

One event creates multiple actions.

This is called Fan-Out Architecture.

---

# Parquet Sink

Spark writes:

data/account_events

Why?

For analytics.

Data team can later:

* Build dashboards
* Run SQL
* Train ML models
* Generate reports

Parquet is used because:

* Columnar
* Compressed
* Fast

In production this would usually be:

S3
ADLS
GCS

instead of local disk.

---

# Email Event Topic

Spark creates:

email-events

Example:

{
"email": "[anurag.dubey@gammaedge.io](mailto:anurag.dubey@gammaedge.io)",
"template": "WELCOME",
"name": "Anurag Dubey"
}

Why create another topic?

Because Spark should not send emails directly.

Spark's job is data processing.

Email service's job is communication.

Separation of concerns.

---

# Email Consumer

Consumer subscribes to:

email-events

Responsibilities:

1. Read event
2. Build email template
3. Call SMTP server
4. Send email

This is a microservice.

It only does one thing.

Send emails.

---

# SMTP Layer

SMTP is the protocol used to deliver email.

Flow:

Email Consumer
|
v
Gmail SMTP
|
v
Recipient Inbox

SMTP acts as the transport layer.

---

# Checkpointing

Spark stores:

checkpoints/

Checkpoint stores:

* Last offset processed
* Query state

Why?

Without checkpoints:

Restart Spark
→ Reprocess everything

With checkpoints:

Restart Spark
→ Continue from last offset

This provides fault tolerance.

---

# Consumer Groups

Kafka consumer:

group_id="email-service"

Kafka remembers:

Last processed offset.

Why?

Consumer restarts should not resend old emails.

Kafka commits offsets.

Consumer resumes from where it stopped.

---

# Structured Logging

Instead of:

print()

Use:

INFO
ERROR
WARNING

Why?

Logs become searchable.

Production tools:

* ELK
* Datadog
* Splunk
* Grafana Loki

can aggregate logs.

---

# Email Status Topic

Production systems usually create:

email-status

Success:

{
"email": "...",
"status": "SENT"
}

Failure:

{
"email": "...",
"status": "FAILED"
}

Why?

Observability.

Business wants to know:

* How many emails were sent?
* How many failed?
* Why did they fail?

---

# Dead Letter Queue (DLQ)

If email fails:

email-events
|
v
Email Consumer
|
+----> email-dlq

Example:

{
"email": "bad-address",
"error": "Invalid recipient"
}

DLQ allows failed events to be replayed later.

Production systems heavily rely on DLQs.

---

# Final Architecture

Producer
|
v
Kafka (user-events)
|
v
Spark Structured Streaming
|
+--------------------+
|                    |
v                    v
Parquet           Kafka (email-events)
(Storage)                  |
v
Email Consumer
|
v
Gmail SMTP
|
v
User

Future Enhancements:

email-status
email-dlq
Airflow
Docker
S3
Monitoring
Metrics
Alerts
