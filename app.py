from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/ping", methods=["GET", "POST"])
def handle_ping():
    query_msg = request.args.get("message")
    
    if query_msg == "ping":
        return "pong"
    return "Message not recognized"

@app.route("/score", methods=["GET", "POST"])
def score():
    anwser = query_msg=request.args.get("message")
    prompt = query_msg=request.args.get("prompt")

    if prompt == "name a state":
        if anwser.lower() in ["california", "texas", "florida"]:
            return "Plankton"
        elif anwser.lower() in ["ohio", "michigan"]:
            return "Too Clever"
        elif anwser.lower() in ["south dakota", "north dakota", "south carolina", "north carolina", "virginia", "west virginia"]:
            return "Schooler"
        elif anwser.lower() in ["oregon", "washington", "nevada", "utah"]:
            return "Rare"
        elif anwser.lower() in ["iowa", "conneticut"]:
            return "Deep Cut"
        elif anwser.lower() in ["Rhode Island"]:
            return "One in a Krillion"
        else:
            return "No Catch"

if __name__ == "__main__":
    app.run(debug=True, port=5000)
