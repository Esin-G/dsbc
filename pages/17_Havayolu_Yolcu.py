# Havayolu Yolcu (Zaman Serileri)

import warnings
from pathlib import Path

import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Havayolu Yolcu')
st.caption('Zaman Serileri')

# Uygulama
import keras
from sklearn.preprocessing import MinMaxScaler
url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/airline-passengers.csv"
dosya = "havayolu_yolcu_lstm_modeli.keras"
data = pd.read_csv(url).iloc[:, 1:2].values
sc = MinMaxScaler().fit(data)
deger = st.number_input("Son ayın değeri", value=float(data[-1][0]))
model = keras.models.load_model(M / dosya)
sonraki = sc.inverse_transform(model.predict(sc.transform([[deger]]).reshape(1, 1, 1), verbose=0))[0][0]
st.metric("Gelecek ay tahmini", f"{sonraki:.1f}")
st.line_chart(data)
