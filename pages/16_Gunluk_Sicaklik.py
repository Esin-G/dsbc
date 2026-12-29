# Günlük Sıcaklık (Zaman Serileri)

import warnings
from pathlib import Path

import joblib
import numpy as np
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Günlük Sıcaklık')
st.caption('Zaman Serileri')

# Uygulama
gun = st.slider("Kaç gün?", 1, 30, 7)
tahmin = joblib.load(M / "gunluk_sicaklik_sarimax_modeli.pkl").forecast(gun)
st.line_chart(np.asarray(tahmin))
