from flask import requests

def send_notification_to_service(title, content, image_url=None):
    notification_payload = {
        "title": title,
        "content": content,
        "imageUrl": image_url
    }

    try:
        response = requests.post(
            "http://notification-service:9000/api/notify",
            json=notification_payload
        )
        response.raise_for_status()
        print("Notification sent successfully")
    except requests.exceptions.RequestException as e:
        print(f"Error sending notification: {e}")