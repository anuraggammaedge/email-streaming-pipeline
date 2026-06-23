import json
from kafka import KafkaConsumer
from app.consumer.email_service import send_email
from app.utils.logger import get_logger
from app.consumer.template_router import EMAIL_CONFIG
from dotenv import load_dotenv
from os import getenv

load_dotenv()

logger = get_logger("email_consumer")

KAFKA_BOOTSTRAP_SERVERS = getenv("KAFKA_BOOTSTRAP_SERVERS")

consumer = KafkaConsumer(
    "email-events",
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    group_id="email-service-v2",
    auto_offset_reset="latest",  # It is only used when Kafka cannot find a committed offset for the consumer group.
    # enable_auto_commit=True,
    enable_auto_commit=False,
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
)

logger.info("Email consumer started")

for message in consumer:
    event = message.value

    logger.info(f"Received event={event}")

    try:
        event_type = event["event_type"]
        email = event["email"]
        name = event["name"]

        config = EMAIL_CONFIG.get(event_type)

        if not config:
            logger.warning(f"Unsupported event_type={event_type}")
            continue

        subject = config["subject"]
        body = config["template"](name)

        send_email(recipient_email=email, subject=subject, body=body)
        consumer.commit()  # Commit the offset after successful processing

        logger.info( f"Email sent event_type={event_type} email={email}")

    except Exception:
        logger.exception(f"Email workflow failed event={event}")
