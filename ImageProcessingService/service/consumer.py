from kafka import KafkaConsumer
import base64
import cv2
import numpy as np
import os
from PIL import Image
import torchvision.utils as vutils
import json
from service.notify import send_notification_to_service
from service.processor import model, process_image

# consumer = KafkaConsumer(
#     'image-topic',
#     bootstrap_servers='localhost:9092',
#     auto_offset_reset='earliest',
#     enable_auto_commit=True,
#     group_id='depth-group',
#     #value_deserializer=lambda x: x.decode('utf-8')
#     value_deserializer=lambda x: x
# )

# consumer = KafkaConsumer(
#     'image-topic',
#     bootstrap_servers='localhost:9092',
#     value_deserializer=lambda v: v 
# )
KAFKA_SERVER = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092')
TOPIC = os.getenv('KAFKA_TOPIC', 'image_topic')
GROUP_ID = os.getenv('KAFKA_GROUP_ID', 'image_processor')

# consumer = KafkaConsumer(
#     'image_topic',
#     bootstrap_servers='localhost:9092',
#     auto_offset_reset='earliest',
#     group_id='image_processor',
#     value_deserializer=lambda x: json.loads(x.decode('utf-8'))
# )

consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=KAFKA_SERVER,
        group_id=GROUP_ID,
        auto_offset_reset='earliest',
        value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

import logging
import os

os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    force=True
)

logging.info("Application started")


def decode_and_save_image(image, file_id, session_id):
    image_name = f'{file_id}_depth.png'
    save_path = f'depth-images/{image_name}'
    depth_map = process_image(image)
    cv2.imwrite(save_path, depth_map)
    logging.info(f"[✔] Saved image to {save_path}")
    send_notification_to_service(
        title="Image Processed",
        content="Your image has been successfully processed!",
        session_id=session_id,
        image_url=f"http://localhost:9010/api/storage/{image_name}"
    )
    print("SAVING")
    return save_path

import io
def consume_images():
    print("CONSUMER IS RUNNING")

    for message in consumer:
        # print("[ℹ] Received image from Kafka.")
        # image_bytes = message.value
        # #print(image_bytes)
        # image = Image.open(io.BytesIO(image_bytes))
        # save_path = decode_and_save_image(image)
        # print("RUNNING SAVE MODEL ")
        print("CONSUMING")

        data = message.value
        image_path = data['path']
        file_id = data['id']
        filename = data['filename']
        session_id = data['sessionId']
        
        image = cv2.imread(image_path)

        if image is None:
            logging.info(f'Could not read image: {image_path}')
        image = Image.open(image_path)
        save_path = decode_and_save_image(image, file_id, session_id)
        logging.info(f"SAVING IMAGE {save_path}")