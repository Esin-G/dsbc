# Sağlık Sigortası (Regresyon)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Sağlık Sigortası')
st.caption('Regresyon')

# Uygulama
yas = st.slider("Yaş", 18, 64, 30)
bmi = st.slider("BMI", 15.0, 54.0, 27.0)
cocuk = st.slider("Çocuk sayısı", 0, 5, 0)
cinsiyet = st.selectbox("Cinsiyet", ["female", "male"])
sigara = st.selectbox("Sigara", ["no", "yes"])
bolge = st.selectbox("Bölge", ["northeast", "northwest", "southeast", "southwest"])
x = pd.DataFrame([{
    "age": yas, "bmi": bmi, "children": cocuk,
    "sex_male": int(cinsiyet == "male"), "smoker_yes": int(sigara == "yes"),
    "region_northwest": int(bolge == "northwest"),
    "region_southeast": int(bolge == "southeast"),
    "region_southwest": int(bolge == "southwest"),
}])
if st.button("Tahmin et"):
    st.success(f"Tahmini ücret: {joblib.load(M / 'sigorta_model.joblib').predict(x)[0]:,.0f}")
