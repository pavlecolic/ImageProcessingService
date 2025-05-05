from flask import Flask, request
from threading import Thread
from service.consumer import consume_messages


app = Flask(__name__)

@app.route('/')
def home():
    return "Depth Service is running."


if __name__ == '__main__':
    Thread(target=consume_messages, daemon=True).start()
    print("APP IS RUNNING")
    app.run(debug=True, port=5000)
