import json
from kafka import KafkaConsumer
from app.utils.logger import get_logger
from dotenv import load_dotenv
from os import getenv

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = getenv("KAFKA_BOOTSTRAP_SERVERS")

logger = get_logger("dql_consumer")

consumer = KafkaConsumer(
    "dead-letter-events",
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    group_id="dead-letter-v2",
    auto_offset_reset="latest",
    enable_auto_commit=True,
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
)

for message in consumer:
    logger.error(f"Invalid Event={message.value}")
