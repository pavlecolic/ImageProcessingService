from kafka import KafkaProducer
import base64
 
producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    #value_serializer=lambda v : v.encode('utf-8')
)

def send_image(image_path, topic='image-topic'):
    try:
        with open(image_path, 'rb') as f:
            image_bytes = f.read()        
        producer.send(topic, image_bytes)
        producer.flush()

        print(f"[✔] Sent image '{image_path}' to Kafka topic '{topic}'.")

    except Exception as e:
        print(f"[✖] Failed to send image: {e}")

if __name__ == "__main__":
    send_image("images/door1.png", "image-topic")