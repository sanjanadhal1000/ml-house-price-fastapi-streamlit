from fastapi import FastAPI
from backend.schema import HouseFeatures
from backend.predictor import predict_price
import logging
import time

# Configure logging
logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s -%(message)s"
)

app = FastAPI(title="House Price Prediction API")

logging.info("House Price Prediction API started")

# Health check
@app.get("/health")
def health():
    return {"status": "API is running"}

# Prediction endpoint
@app.post("/predict")
def predict(features: HouseFeatures):

    start_time = time.time()

    logging.info("Prediction request received")

    try:
        price = predict_price(features)

        latency = time.time() - start_time

        logging.info(f"Prediction completed in {latency:.4f} seconds")

        return {
            "predicted_price": round(price, 2),
            "latency_seconds": round(latency, 4)
        }

    except Exception as e:

        logging.error(f"Prediction failed: {str(e)}")

        return {"error": "Prediction failed"}