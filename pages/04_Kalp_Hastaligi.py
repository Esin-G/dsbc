# Kalp Hastalığı (Sınıflandırma)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

proje = "Kalp Hastalığı"
st.title('Kalp Hastalığı')
st.caption('Sınıflandırma')

# Uygulama
dosya = "kalp_hastaligi_modeli.pkl"
ornek = {"age": 55, "sex": 1, "cp": 3, "trestbps": 130, "chol": 240, "fbs": 0, "restecg": 1,
         "thalach": 150, "exang": 0, "oldpeak": 1.0, "slope": 2, "ca": 0, "thal": 3}
secenek = {"sex": [0, 1], "cp": [1, 2, 3, 4], "fbs": [0, 1], "restecg": [0, 1, 2],
           "exang": [0, 1], "slope": [1, 2, 3], "ca": [0, 1, 2, 3], "thal": [3, 6, 7]}
st.write("Değerleri tabloda değiştirebilirsiniz.")
ayar = dict(zip(secenek, map(lambda v: st.column_config.SelectboxColumn(options=v), secenek.values())))
x = st.data_editor(pd.DataFrame([ornek]), column_config=ayar, hide_index=True, key=proje)
if st.button("Tahmin et"):
    model = joblib.load(M / dosya)
    y = model.predict(x)[0]
    st.success("Sonuç: " + ("Hastalık riski var" if y == 1 else "Risk düşük"))
    st.caption("Ders çalışmasıdır, tıbbi teşhis için kullanılamaz.")
