import os

from fastapi import FastAPI

from .predictor import prediksi_url
from .schemas import PredictRequest, PredictResponse

app = FastAPI(title="JudiGuard Model API")


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/ready")
def readiness_check():
    # Importing the predictor loads the artifact before the API can serve requests.
    return {"status": "ready", "model_version": os.getenv("MODEL_VERSION", "v1.0.0")}


@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    return prediksi_url(request.url)
