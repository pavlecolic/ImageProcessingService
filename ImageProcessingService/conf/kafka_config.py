import os

KAFKA_SERVER = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
TOPIC = os.getenv('KAFKA_TOPIC', 'image_topic')
GROUP_ID = os.getenv('KAFKA_GROUP_ID', 'image_processor')