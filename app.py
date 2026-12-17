import random

from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

image = ""
status = 0
round_wait = 0
ready_players = set()
pressed_players = set()
react_winner = 0
react_wins = [0, 0]
balloon_location = [0, 0]
tag_location = [[0, 0], [0, 0]]
roles = ["", ""]
tag_ready_players = set()
tag_orbs_locations = []


@app.route("/ping", methods=["GET", "POST"])
def handle_ping():
    return "pong"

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

@app.route("/test/react/assign_location", methods=["POST"])
def assign_location():
    global balloon_location
    balloon_location = [str(random.randint(-180, 180)), str(random.randint(-90, 90))]
    return "assigned"

@app.route("/test/react/get_info", methods=["GET"])
def get_time():
    global round_wait, balloon_location
    return [str(round_wait), balloon_location[0], balloon_location[1]]

@app.route('/test/react/queue_round', methods=['POST', 'GET'])
def queue():
    global ready_players, pressed_players, react_winner
    player_number = request.args.get('player')
    was_ready = len(ready_players) == 2
    if player_number in ('1', '2'):
        ready_players.add(player_number)

    if len(ready_players) == 2:
        if not was_ready:
            react_winner = 0
            pressed_players = set()
        return 'GO'
    
    return 'WAITING'    

@app.route("/test/react/reset_queue", methods = ["POST"])
def reset_react_queue():
    global ready_players, pressed_players, react_winner
    ready_players = set()
    pressed_players = set()
    react_winner = 0
    return "reset"

@app.route("/test/react/log_score", methods = ["POST", "GET"])
def log_score():
    global react_winner, react_wins, pressed_players
    player_number = request.args.get('player')
    if player_number in ('1', '2'):
        pressed_players.add(player_number)
        if react_winner == 0:
            react_winner = player_number
            if player_number == '1':
                react_wins[0] += 1
            else:
                react_wins[1] += 1

    if len(pressed_players) == 2:
        return str(react_winner)

    return 'WAITING'

@app.route("/test/react/reset_wins", methods = ["POST"])
def reset_react_score():
    global react_wins
    react_wins = [0, 0]
    return "reset"

@app.route("/test/react/get_wins", methods = ["GET"])
def get_react_wins():
    global react_wins
    return f"{react_wins[0]}{react_wins[1]}"

@app.route("/test/tag/sendxy", methods = ["POST"])
def send_tag_xy():
    player = request.args.get("player")
    xcor = request.args.get("x")
    ycor = request.args.get("y")
    global tag_location
    tag_location[int(player)-1] = [xcor, ycor]
    return "done"

@app.route("/test/tag/reset_locations", methods=["POST"])
def reset_tag_locations():
    global tag_location
    tag_location = [[0, 0], [0, 0]]

@app.route("/test/tag/getxy", methods=["GET"])
def send_tag_location():
    player = request.args.get("player")
    global tag_location
    return [str(tag_location[int(player)-1][0]), str(tag_location[int(player)-1][1])]

@app.route("/test/tag/assign_roles", methods=["POST"])
def assign_tag_roles():
    global roles
    randomnum = random.randint(1, 2)
    if randomnum == 1:
        roles = ["it", "runner"]
    else:
        roles = ["runner", "it"]
    return "assigned"

@app.route("/test/tag/get_role", methods = ["GET"])
def get_tag_roles():
    global roles
    player = request.args.get("player")
    return str(roles[int(player)-1])

@app.route("/test/tag/queue_round", methods=["POST", "GET"])
def tag_queue():
    global tag_ready_players
    player_number = request.args.get("player")
    if player_number in ("1", "2"):
        tag_ready_players.add(player_number)

    if len(tag_ready_players) == 2:
        return "GO"

    return "WAITING"

@app.route("/test/tag/caught", methods = ["GET"])
def tag_caught():
    global tag_location
    p1x = request.args.get("p1x", tag_location[0][0])
    p1y = request.args.get("p1y", tag_location[0][1])
    p2x = request.args.get("p2x", tag_location[1][0])
    p2y = request.args.get("p2y", tag_location[1][1])

    mh_1 = abs(float(p1x) - float(p2x))
    mh_2 = abs(float(p1y) - float(p2y))
    if mh_1 + mh_2 <= 25:
        return "caught"
    else:
        return "not caught"

@app.route("/test/tag/reset_queue", methods=["POST", "GET"])
def reset_tag_queue():
    global tag_ready_players
    tag_ready_players = set()
    return "reset"

@app.route("/test/tag/orbs/assign_locations", methods=["POST"])
def assign_orb_locations():
    global tag_orbs_locations
    tag_orbs_locations = []
    for i in range (2):
        tag_orbs_locations.append([str(random.randint(-180, 180)), str(random.randint(-90, 90)), "speed"])
        tag_orbs_locations.append([str(random.randint(-180, 180)), str(random.randint(-90, 90)), "invis"])
    return "assigned"

@app.route("/test/tag/orbs/get_orb_info", methods = ["GET"])
def get_orb_info():
    global tag_orbs_locations
    timer = int(request.args.get("timer"))
    print(f"timer: {timer}")
    rounded_time = round(timer/15)*15
    print(f"rounded time: {rounded_time}")
    index = rounded_time/15
    print(f"index: {index}")
    return tag_orbs_locations[int(index)-1]

if __name__ == "__main__":
    app.run(debug=True, port=5000)
