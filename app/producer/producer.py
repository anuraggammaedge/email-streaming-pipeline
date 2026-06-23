import json
from kafka import KafkaProducer

TOPIC_NAME = "user-events"

producer = KafkaProducer(
    bootstrap_servers="kafka:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    compression_type="snappy",  # Optional: Use compression to reduce network bandwidth
    acks=1,
    batch_size=65536,
    linger_ms=50,
    max_in_flight_requests_per_connection=5,
)


def publish_event(event: dict):
    producer.send(TOPIC_NAME, value=event)


def create_account():
    event = {
        "event_type": "ACCOUNT_CREATED",
        "user_id": 1234,
        "name": "Anurag Dubey",
        "email": "anurag.dubey@gammaedge.io",
    }

    publish_event(event)


def update_account():
    event = {
        "event_type": "ACCOUNT_UPDATED",
        "user_id": 1234,
        "name": "Anurag Dubey",
        "email": "anurag.dubey@gammaedge.io",
    }

    publish_event(event)


def delete_account():
    event = {
        "event_type": "ACCOUNT_DELETED",
        "user_id": 1234,
        "name": "Anurag Dubey",
        "email": "anurag.dubey@gammaedge.io",
    }

    publish_event(event)


if __name__ == "__main__":
    create_account()
    # update_account()
    # delete_account()
    producer.flush()  # Ensure all messages are sent before closing the producer
    producer.close()
