from flask import Flask, request, jsonify
import logging
import time
from model import baseline_model, improved_model

app = Flask(__name__)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

@app.route("/predict", methods=["GET"])
def predict():
    country = request.args.get("country", "all")

    start_time = time.time()
    baseline_pred = baseline_model(10)
    improved_pred = improved_model(10)
    latency = time.time() - start_time

    logging.info(f"Prediction request for country={country}, latency={latency}")

    return jsonify({
        "country": country,
        "baseline_prediction": baseline_pred,
        "improved_prediction": improved_pred
    })

if __name__ == "__main__":
    app.run()
