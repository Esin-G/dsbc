# Araba Fiyatı (Regresyon)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

proje = "Araba Fiyatı"
st.title('Araba Fiyatı')
st.caption('Regresyon')

# Uygulama
dosya = "araba_fiyat_modeli.pkl"
ornek = {"symboling": 1, "fueltype": "gas", "aspiration": "std", "doornumber": "four",
         "carbody": "sedan", "drivewheel": "fwd", "enginelocation": "front", "wheelbase": 97.0,
         "carlength": 173.2, "carwidth": 65.5, "carheight": 54.1, "curbweight": 2414,
         "enginetype": "ohc", "cylindernumber": "four", "enginesize": 120, "fuelsystem": "mpfi",
         "boreratio": 3.31, "stroke": 3.29, "compressionratio": 9.0, "horsepower": 95,
         "peakrpm": 5200, "citympg": 24, "highwaympg": 30, "marka": "toyota"}
secenek = {"fueltype": ["diesel", "gas"], "aspiration": ["std", "turbo"], "doornumber": ["four", "two"],
           "carbody": ["convertible", "hardtop", "hatchback", "sedan", "wagon"],
           "drivewheel": ["4wd", "fwd", "rwd"], "enginelocation": ["front", "rear"],
           "enginetype": ["dohc", "dohcv", "l", "ohc", "ohcf", "ohcv", "rotor"],
           "cylindernumber": ["two", "four", "five", "six", "eight", "twelve"],
           "fuelsystem": ["1bbl", "2bbl", "4bbl", "idi", "mfi", "mpfi", "spdi", "spfi"],
           "marka": ["alfa-romero", "audi", "bmw", "buick", "chevrolet", "dodge", "honda", "isuzu",
                     "jaguar", "mazda", "mercury", "mitsubishi", "nissan", "peugeot", "plymouth",
                     "porsche", "renault", "saab", "subaru", "toyota", "volkswagen", "volvo"]}
st.write("Değerleri tabloda değiştirebilirsiniz.")
ayar = dict(zip(secenek, map(lambda v: st.column_config.SelectboxColumn(options=v), secenek.values())))
x = st.data_editor(pd.DataFrame([ornek]), column_config=ayar, hide_index=True, key=proje)
if st.button("Tahmin et"):
    model = joblib.load(M / dosya)
    y = model.predict(x)[0]
    st.success(f"Tahmini fiyat: {y:,.0f}")
