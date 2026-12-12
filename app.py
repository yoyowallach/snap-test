import random

from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

image = ""


@app.route("/ping", methods=["GET", "POST"])
def handle_ping():
    query_msg = request.args.get("message")
    if query_msg == "ping":
        return "pong"
    return "Message not recognized"

@app.route("/store", methods=["GET", "POST"])
def store_image():
    global image
    payload = request.get_data(as_text=True)

    if payload:
        image = payload
        print("Received payload length:", len(image))
        return "done"

    return "empty payload", 400

@app.route("/get", methods=["GET"])
def get_image():
    if image:
        return image, 200, {"Content-Type": "application/json"}
    return "[]", 200, {"Content-Type": "application/json"}

@app.route("/test/room/join/<player_number>", methods = ["GET", "POST"])
def join_room():
    return str(player_number)

@app.route("/test/react/assign_time", methods=["GET"])
def assign_time():
    return str(random.randint(3, 10))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
