# Oyun (Öneri Sistemleri)

import warnings
from pathlib import Path

import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Oyun')
st.caption('Öneri Sistemleri')

# Uygulama
st.write("Counter-Strike Global Offensive oynayanlar için öneriler")
st.dataframe(pd.read_csv(M / "benzer_oyunlar.csv"), hide_index=True)
