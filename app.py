from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

image = 0

@app.route("/ping", methods=["GET", "POST"])
def handle_ping():
    query_msg = request.args.get("message")
    if query_msg == "ping":
        return "pong"
    return "Message not recognized"

@app.route("/store", methods=["GET", "POST"])
def store_image():
    image = request.args.get("message")
    print(image)
    print("recieved")
    return "done"

@app.route("/recieve", methods=["GET"])
def send_image():
    return image

if __name__ == "__main__":
    app.run(debug=True, port=5000)
