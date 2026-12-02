
from flask import Flask, jsonify, request

app = Flask(__name__)

subscribers = []

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Telecom Subscriber Provisioning API is running"
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200

@app.route("/subscribers", methods=["GET"])
def get_subscribers():
    return jsonify(subscribers), 200

@app.route("/subscribers", methods=["POST"])
def create_subscriber():
    data = request.get_json()

    if not data or "name" not in data or "plan" not in data:
        return jsonify({
            "error": "Name and plan are required"
        }), 400

    subscriber = {
        "id": len(subscribers) + 1,
        "name": data["name"],
        "plan": data["plan"],
        "status": "inactive"
    }

    subscribers.append(subscriber)

    return jsonify(subscriber), 201

@app.route("/subscribers/<int:subscriber_id>/activate", methods=["POST"])
def activate_subscriber(subscriber_id):
    for subscriber in subscribers:
        if subscriber["id"] == subscriber_id:
            subscriber["status"] = "active"
            return jsonify({
                "message": "Subscriber activated successfully",
                "subscriber": subscriber
            }), 200

    return jsonify({
        "error": "Subscriber not found"
    }), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
