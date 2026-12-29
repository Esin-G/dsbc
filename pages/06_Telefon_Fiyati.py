# Telefon Fiyatı (Sınıflandırma)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

proje = "Telefon Fiyatı"
st.title('Telefon Fiyatı')
st.caption('Sınıflandırma')

# Uygulama
dosya = "telefon_fiyat_modeli.pkl"
ornek = {"battery_power": 1200, "blue": 1, "clock_speed": 1.5, "dual_sim": 1, "fc": 4, "four_g": 1,
         "int_memory": 32, "m_dep": 0.5, "mobile_wt": 140, "n_cores": 4, "pc": 10, "px_height": 650,
         "px_width": 1250, "ram": 2100, "sc_h": 12, "sc_w": 6, "talk_time": 11, "three_g": 1,
         "touch_screen": 1, "wifi": 1}
secenek = {}
st.write("Değerleri tabloda değiştirebilirsiniz.")
ayar = dict(zip(secenek, map(lambda v: st.column_config.SelectboxColumn(options=v), secenek.values())))
x = st.data_editor(pd.DataFrame([ornek]), column_config=ayar, hide_index=True, key=proje)
if st.button("Tahmin et"):
    model = joblib.load(M / dosya)
    y = model.predict(x)[0]
    st.success(f"Fiyat sınıfı: {y} (0: düşük, 3: çok yüksek)")
