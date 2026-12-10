from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/ping", methods=["GET", "POST"])
def handle_ping():
    query_msg = request.args.get("message")
    print("endpoint hit")
    
    if query_msg == "ping":
        return "pong"
    
    return "Message not recognized"

if __name__ == "__main__":
    # Explicitly set port 5000
    app.run(debug=True, port=5000)
