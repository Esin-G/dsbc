# Şarap Türleri (Kümeleme)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Şarap Türleri')
st.caption('Kümeleme')

# Uygulama
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
veri = None
from sklearn.datasets import load_wine
veri = load_wine(as_frame=True).data
dosya = "sarap_kumeleme_modeli.pkl"
if veri is not None:
    olcekli = StandardScaler().fit_transform(SimpleImputer(strategy="median").fit_transform(veri))
    kume = joblib.load(M / dosya).predict(olcekli)
    st.dataframe(veri.assign(Kume=kume).head(200))
    st.bar_chart(pd.Series(kume).value_counts())
    st.write("Küme ortalamaları")
    st.dataframe(veri.groupby(kume).mean())
