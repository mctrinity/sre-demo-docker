from flask import Flask, jsonify
import time, random
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# Attach Prometheus metrics AFTER creating the Flask app
metrics = PrometheusMetrics(app)

@app.route("/")
def index():
    return "Hello from SRE Demo App! 🚀"
    
@app.route("/health")
def health():
    return jsonify(status="ok"), 200

@app.route("/api")
def api():
    latency = random.uniform(0.05, 0.5)
    time.sleep(latency)
    if random.random() < 0.05:  # 5% error rate
        return jsonify(error="Something went wrong"), 500
    return jsonify(message="Hello from SRE demo!", latency=latency)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
