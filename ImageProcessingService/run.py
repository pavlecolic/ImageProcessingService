from flask import Flask
from threading import Thread
from service.consumer import consume_images
from service.processor import load_model


app = Flask(__name__)

@app.route('/')
def home():
    return "Depth Service is running."


@app.before_first_request
def startup():
    load_model()

if __name__ == '__main__':
    Thread(target=consume_images, daemon=True).start()
    print("APP IS RUNNING")
    app.run(debug=True, port=5000)
