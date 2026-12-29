# Ülke Gelişmişliği (Kümeleme)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

proje = "Ülke Gelişmişliği"
st.title('Ülke Gelişmişliği')
st.caption('Kümeleme')

# Uygulama
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
veri = None
csv_adi = "CC GENERAL.csv" if proje == "Kredi Kartı" else "Country-data.csv"
dosya = "kredi_karti_kumeleme_modeli.pkl" if proje == "Kredi Kartı" else "ulke_gelismislik_modeli.pkl"
yuklenen = st.file_uploader(f"Eğitimde kullanılan {csv_adi} dosyasını yükleyin", type="csv")
if yuklenen is not None:
    tablo = pd.read_csv(yuklenen)
    veri = tablo.drop(columns=["CUST_ID", "country"], errors="ignore")
if veri is not None:
    olcekli = StandardScaler().fit_transform(SimpleImputer(strategy="median").fit_transform(veri))
    kume = joblib.load(M / dosya).predict(olcekli)
    st.dataframe(veri.assign(Kume=kume).head(200))
    st.bar_chart(pd.Series(kume).value_counts())
    st.write("Küme ortalamaları")
    st.dataframe(veri.groupby(kume).mean())
