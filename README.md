### House Price Prediction System (Capstone Project)

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![Docker](https://img.shields.io/badge/Docker-Container-blue)
![ML](https://img.shields.io/badge/MachineLearning-XGBoost-orange)

This project is an end-to-end machine learning system that predicts house prices based on property features such as area, number of bedrooms, bathrooms, age, location, and property type.

The project demonstrates ML model development, API deployment, frontend interface, and containerized deployment using Docker.

## Features

Data preprocessing and exploratory data analysis

Machine learning model training using XGBoost

ML pipeline for scalable model training

REST API built with FastAPI

Interactive frontend using Streamlit

Dockerized deployment

API monitoring with logging and latency tracking

## Project Architecture
User → Streamlit UI → FastAPI Backend → ML Model → Prediction

## Tech Stack

Python

Pandas

Scikit-Learn

XGBoost

FastAPI

Streamlit

Docker

## API Endpoints

# Health Check
GET /health

Response:

{
 "status": "API is running"
}

# Predict House Price
POST /predict

Example request:

{
 "area":1200,
 "bedrooms":3,
 "bathrooms":2,
 "age":5,
 "location":"Urban",
 "property_type":"Apartment"
}

Response:

{
  "predicted_price": 9790719,
  "latency_seconds": 0.1529
}

## Running the Project

# Run Backend
uvicorn backend.main:app --reload

Open:

http://localhost:8000/docs

# Run Frontend
streamlit run frontend_api/app.py

Open:

http://localhost:8501

# Run using Docker
docker compose up --build

## Demo

### FastAPI API Documentation
![FastAPI Docs](screenshots/fastapi_docs_backend.png)

### Streamlit Frontend
![Streamlit UI](screenshots/streamlit_prediction_ui_frontend.png)

## Project Structure

ml-house-price-fastapi-streamlit
|
|
|- backend
|  |- models
|     |- best_model.pkl
|  |- main.py
|  |- predictor.py
|  |- schema.py
|
|- data
|  |- house_prices.csv
| 
|- frontend
|  |- app.py
|
|- ml_pipeline
|  |- data
|     |- evaluate.py
|     |- pipeline.py
|     |- preprocessing.py
|     |- train.py
|
|- models
|  |- model.pkl
|
|- screenshots
|  |- fastapi_docs_backend.png
|  |- streamlit_prediction_ui_frontend.png
|
|- src
|  |- eda.py
|  |- train_baseline.py
|
|- .gitignore
|- docker-compose.yml
|- Dockerfile
|- README.md
|- requirements.txt

## Author:
Sanjana Dhal

