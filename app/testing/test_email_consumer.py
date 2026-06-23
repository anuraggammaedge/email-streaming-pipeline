import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "email-events",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
)

print("Listening...")

for message in consumer:
    print("Received Event:")
    print(message.value)
    
    event = message.value
