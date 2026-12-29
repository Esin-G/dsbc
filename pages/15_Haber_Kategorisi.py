# Haber Kategorisi (NLP)

import warnings
from pathlib import Path

import joblib
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

proje = "Haber Kategorisi"
st.title('Haber Kategorisi')
st.caption('NLP')

# Uygulama
dosya = "sahte_haber_svm.pkl" if proje == "Sahte Haber" else "haber_kategori_modeli.pkl"
metin = st.text_area("İngilizce haber metni", height=200)
if st.button("Tahmin et") and metin.strip():
    st.success(f"Tahmin: {joblib.load(M / dosya).predict([metin])[0]}")
