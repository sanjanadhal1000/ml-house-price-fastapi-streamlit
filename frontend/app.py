import streamlit as st
import requests

st.title("🏠 House Price Prediction")

area = st.number_input("Area (sqft)", min_value=100)
bedrooms = st.number_input("Bedrooms", min_value=1)
bathrooms = st.number_input("Bathrooms", min_value=1)
age = st.number_input("Property Age", min_value=0)

location = st.selectbox("Location", ["Rural", "Suburb"])
property_type = st.selectbox("Property Type", ["House", "Villa"])

if st.button("Predict Price"):

    url = "http://127.0.0.1:8000/predict"

    data = {
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "age": age,
        "location": location,
        "property_type": property_type
    }

    response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()["predicted_price"]
        st.success(f"Estimated Price: ₹{int(result):,}")
    else:
        st.error("Prediction failed")