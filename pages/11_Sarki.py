# Şarkı (Öneri Sistemleri)

import warnings
from pathlib import Path

import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Şarkı')
st.caption('Öneri Sistemleri')

# Uygulama
from scipy import spatial
from sklearn.preprocessing import StandardScaler
df = pd.read_csv(M / "sarkilar.csv")
ara = st.text_input("Şarkı adı ara", "Comedy")
bulunan = df[df["track_name"].str.contains(ara, case=False, regex=False)].head(50)
if bulunan.empty:
    st.warning("Şarkı bulunamadı.")
else:
    etiket = bulunan["track_name"] + " - " + bulunan["artists"]
    sira = st.selectbox("Şarkı seçin", bulunan.index, format_func=etiket.get)
    oz = StandardScaler().fit_transform(df.drop(columns=["track_name", "artists"]))
    df["benzerlik"] = 1 - spatial.distance.cdist(oz[[sira]], oz, metric="cosine")[0]
    st.dataframe(df.drop(index=sira).nlargest(10, "benzerlik")[["track_name", "artists", "benzerlik"]], hide_index=True)
