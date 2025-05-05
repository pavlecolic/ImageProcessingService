from kafka import KafkaConsumer
import base64
import cv2
import numpy as np
import os
import logging
import torchvision.utils as vutils
import json

from PIL import Image

from service.notify import send_notification_to_service
from service.processor import process_image
from conf.kafka_config import KAFKA_SERVER, TOPIC, GROUP_ID
from conf.service_config import STORAGE_SERVICE_URL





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
    try: 
        depth_map = process_image(image)
        cv2.imwrite(save_path, depth_map)
        logging.info(f"[✔] Saved image to {save_path}")
        send_notification_to_service(
            title="Image Processed",
            content="Your image has been successfully processed!",
            session_id=session_id,
            image_url=f"{STORAGE_SERVICE_URL}/{image_name}"
        )
        print("SAVING")
    except Exception as e:
        logging.exception(f"❌ Error processing image {file_id}: {e}")
    return save_path


from queue import Queue

message_queue = Queue()

def consume_messages():
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=KAFKA_SERVER,
        group_id=GROUP_ID,
        auto_offset_reset='earliest',
        value_deserializer=lambda x: json.loads(x.decode('utf-8'))
    )
    print("CONSUMER IS RUNNING")
    logging.info("🔄 Kafka consumer loop started")  
    for message in consumer:
        logging.info(f"Consumed message: {message.value}")
        message_queue.put(message.value)
        # data = message.value
        # image_path = data['path']
        # file_id = data['id']
        # session_id = data['sessionId']
        # try: 
        #     image = cv2.imread(image_path)

        #     if image is None:
        #         logging.info(f'Could not read image: {image_path}')
        #     image = Image.open(image_path)
        #     save_path = decode_and_save_image(image, file_id, session_id)
        #     logging.info(f"SAVING IMAGE {save_path}")
        # except Exception as e:
        #     logging.exception(f"❌ Failed to handle image {file_id}: {e}")



from service.consumer import logging
import threading
from service.consumer import message_queue
from service.notify import send_notification_to_service
from conf.service_config import STORAGE_SERVICE_URL
import time

def process_image_message():
    while True:
        try:
            # Block until a new message is received from the queue
            data = message_queue.get()
            
            if data:
                image_path = data['path']
                file_id = data['id']
                session_id = data['sessionId']
                try: 
                    image = cv2.imread(image_path)

                    if image is None:
                        logging.info(f'Could not read image: {image_path}')
                    image = Image.open(image_path)
                    save_path = decode_and_save_image(image, file_id, session_id)
                    logging.info(f"SAVING IMAGE {save_path}")
                except Exception as e:
                    logging.exception(f"❌ Failed to handle image {file_id}: {e}")
            time.sleep(1) 
        except Exception as e:
            logging.error(f"Error processing image: {e}")

worker_thread = threading.Thread(target=process_image_message, daemon=True)
worker_thread.start()


