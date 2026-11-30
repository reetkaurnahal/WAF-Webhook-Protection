
from flask import Flask, request, jsonify
import logging

app = Flask(__name__)

# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Home endpoint
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "WAF Webhook POC Application is running"
    }), 200


# Health check endpoint
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# Simulated Razorpay webhook endpoint
@app.route("/webhook/razorpay", methods=["POST"])
def razorpay_webhook():
    try:
        payload = request.get_json(silent=True)

        if payload is None:
            return jsonify({
                "status": "error",
                "message": "Invalid or missing JSON payload"
            }), 400

        # Log received webhook payload
        app.logger.info("Webhook received: %s", payload)

        return jsonify({
            "status": "success",
            "message": "Webhook received successfully"
        }), 200

    except Exception:
        app.logger.exception("Error processing webhook")
        return jsonify({
            "status": "error",
            "message": "Internal server error"
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

