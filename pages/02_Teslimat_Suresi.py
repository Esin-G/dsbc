# Teslimat Süresi (Regresyon)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

proje = "Teslimat Süresi"
st.title('Teslimat Süresi')
st.caption('Regresyon')

# Uygulama
dosya = "teslimat_modeli.pkl"
ornek = {"Delivery_person_Age": 30, "Delivery_person_Ratings": 4.6,
         "Restaurant_latitude": 12.97, "Restaurant_longitude": 77.59,
         "Delivery_location_latitude": 13.02, "Delivery_location_longitude": 77.64,
         "Weatherconditions": "conditions Sunny", "Road_traffic_density": "Medium",
         "Vehicle_condition": 1, "Type_of_order": "Meal", "Type_of_vehicle": "motorcycle",
         "multiple_deliveries": 1, "Festival": "No", "City": "Metropolitian", "mesafe_km": 7.8}
secenek = {"Weatherconditions": ["conditions Cloudy", "conditions Fog", "conditions Sandstorms",
                                 "conditions Stormy", "conditions Sunny", "conditions Windy"],
           "Road_traffic_density": ["Low", "Medium", "High", "Jam"],
           "Type_of_order": ["Buffet", "Drinks", "Meal", "Snack"],
           "Type_of_vehicle": ["bicycle", "electric_scooter", "motorcycle", "scooter"],
           "Festival": ["No", "Yes"], "City": ["Metropolitian", "Semi-Urban", "Urban"]}
st.write("Değerleri tabloda değiştirebilirsiniz.")
ayar = dict(zip(secenek, map(lambda v: st.column_config.SelectboxColumn(options=v), secenek.values())))
x = st.data_editor(pd.DataFrame([ornek]), column_config=ayar, hide_index=True, key=proje)
if st.button("Tahmin et"):
    model = joblib.load(M / dosya)
    y = model.predict(x)[0]
    st.success(f"Tahmini süre: {y:.1f} dakika")
