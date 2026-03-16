# YouTube Virality Predictor

A machine learning system that predicts whether a YouTube video is likely to go viral.

## Tech Stack
Python
Scikit-learn
FastAPI
Streamlit

## Architecture
Streamlit UI → FastAPI Backend → ML Model

## Features
Predict virality using engagement metrics
REST API for predictions
Interactive UI

## Run Locally

1. Install dependencies
pip install -r requirements.txt

2. Start API
uvicorn src.api:app --reload

3. Start frontend
streamlit run app/streamlit_app.py