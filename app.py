from flask import Flask, request

app = Flask(__name__)

@app.route("/ping", methods = ["GET", "POST"])
def handle_ping():
    query_msg = request.args.get("message")
    print("endpoint hit")
    if query_msg == "ping":
        return "pong"

if __name__ == "__main__":
    app.run(debug=True);