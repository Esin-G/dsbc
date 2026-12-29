# Kitap (Öneri Sistemleri)

import warnings
from pathlib import Path

import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Kitap')
st.caption('Öneri Sistemleri')

# Uygulama
kitaplar = pd.read_csv(M / "populer_kitaplar.csv")
adet = st.slider("Kaç kitap?", 5, 50, 10)
st.dataframe(kitaplar.nlargest(adet, "agirlikli_puan")[["title", "authors", "agirlikli_puan"]], hide_index=True)
