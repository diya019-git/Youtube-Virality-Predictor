from fastapi import FastAPI
from src.schema import VideoFeatures
from src.predict import predict_viral

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Virality Predictor API is running"}

@app.post("/predict")
def predict(data: VideoFeatures):
    result = predict_viral(data)
    return {"viral_prediction": result}