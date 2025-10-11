import streamlit as st
import joblib as jl
import numpy as np


model = jl.load("line.plk")


st.title("🚲 Car Price Prediction App")
st.write("Predict car price using a Linear Regression model.")


Engine_volume = st.number_input("Engine Volume (liters)", value=0.0, format="%.2f")
Mileage = st.number_input("Mileage (km/l)", value=0.0, format="%.2f")
Airbags = st.number_input("Number of Airbags", value=0)
Cylinders = st.number_input("Number of Cylinders", value=0)
Car_Age = st.number_input("Car Age (years)", value=0)
Log_Mileages = st.number_input("Log_Mileage", value=0.0, format="%.4f")
Mileage_sq = st.number_input("Mileage_sq", value=0.0, format="%.4f")

features = np.array([[Engine_volume, Mileage, Airbags, Cylinders, Car_Age,Log_Mileages,Mileage_sq]])

if st.button("Predict Price"):
    prediction = model.predict(features)
    st.success(f"🔮 Car Price : {int(prediction[0])}")


st.caption("Built with Intelligence")