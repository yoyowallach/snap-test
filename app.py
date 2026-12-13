import random

from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

image = ""
status = 0
round_wait = 0
ready_players = set()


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

@app.route("/test/room/join/", methods = ["GET", "POST"])
def join_room():
    # player_number = request.args.get("player")
    global status
    status += 1
    return str(status)

@app.route("/test/room/reset", methods = ["POST", "GET"])
def reset_room():
    global status
    status = 0
    return "reset"

@app.route("/test/react/assign_time", methods=["POST", "GET"])
def assign_time():
    global round_wait
    round_wait = random.randint(3, 10)
    return "assigned"

@app.route("/test/react/get_time", methods=["GET"])
def get_time():
    global round_wait
    return str(round_wait)

@app.route('/test/react/queue_round', methods=['POST', 'GET'])
def queue():
    global ready_players
    player_number = request.args.get('player')
    if player_number in ('1', '2'):
        ready_players.add(player_number)

    if len(ready_players) == 2:
        return 'GO'
    
    return 'WAITING'    

@app.route("/test/react/reset_queue", methods = ["POST"])
def reset_react_queue():
    global ready_players
    ready_players = set()
    return "reset"

if __name__ == "__main__":
    app.run(debug=True, port=5000)
