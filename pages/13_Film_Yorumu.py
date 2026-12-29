# Film Yorumu (NLP)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Film Yorumu')
st.caption('NLP')

# Uygulama
import keras
metin = st.text_area("İngilizce film yorumu", "this movie was fantastic and the acting was brilliant")
if st.button("Analiz et"):
    temiz = (pd.Series([metin]).str.lower()
             .str.replace("<br />", " ", regex=False)
             .str.replace("n't", " not", regex=False)
             .str.replace(r"[^a-z\s]", " ", regex=True)
             .str.replace(r"\s+", " ", regex=True).str.strip())
    x = joblib.load(M / "film_duygu_tfidf.joblib").transform(temiz).toarray().astype("float32")
    p = float(keras.models.load_model(M / "film_duygu_dl.keras").predict(x, verbose=0)[0][0])
    st.success(f"{'Olumlu' if p > 0.5 else 'Olumsuz'} (olumlu olasılığı: {p:.2f})")
