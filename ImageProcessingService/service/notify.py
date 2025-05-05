import requests
import logging
from conf.service_config import NOTIFY_SERVICE_URL

def send_notification_to_service(title, content, session_id, image_url=None):
    notification_payload = {
        "title": title,
        "content": content,
        "imageUrl": image_url,
        "sessionId": session_id
    }

    try:
        response = requests.post(
            NOTIFY_SERVICE_URL,
            json=notification_payload
        )
        response.raise_for_status()
        logging.info("Notification sent successfully")
        print("Notification sent successfully")
    except requests.exceptions.RequestException as e:
        logging.info(f"Error sending notification: {e}")
        print(f"Error sending notification: {e}")