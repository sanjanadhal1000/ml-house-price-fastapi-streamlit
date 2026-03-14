import joblib
import pandas as pd

model = joblib.load("backend/models/best_model.pkl")

def predict_price(features):

    data = pd.DataFrame([{
        "area": features.area,
        "bedrooms": features.bedrooms,
        "bathrooms": features.bathrooms,
        "age": features.age,
        "location_Rural": 1 if features.location == "Rural" else 0,
        "location_Suburb": 1 if features.location == "Suburb" else 0,
        "property_type_House": 1 if features.property_type == "House" else 0,
        "property_type_Villa": 1 if features.property_type == "Villa" else 0
    }])

    prediction = float(model.predict(data)[0])

    return prediction