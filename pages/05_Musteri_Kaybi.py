# Müşteri Kaybı (Sınıflandırma)

import warnings
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

proje = "Müşteri Kaybı"
st.title('Müşteri Kaybı')
st.caption('Sınıflandırma')

# Uygulama
dosya = "musteri_kaybi_modeli.pkl"
ornek = {"gender": "Female", "SeniorCitizen": 0, "Partner": "No", "Dependents": "No", "tenure": 5,
         "PhoneService": "Yes", "MultipleLines": "No", "InternetService": "Fiber optic",
         "OnlineSecurity": "No", "OnlineBackup": "No", "DeviceProtection": "No", "TechSupport": "No",
         "StreamingTV": "No", "StreamingMovies": "No", "Contract": "Month-to-month",
         "PaperlessBilling": "Yes", "PaymentMethod": "Electronic check",
         "MonthlyCharges": 75.0, "TotalCharges": 375.0}
evet = ["No", "Yes"]
net = ["No", "No internet service", "Yes"]
secenek = {"gender": ["Female", "Male"], "SeniorCitizen": [0, 1], "Partner": evet, "Dependents": evet,
           "PhoneService": evet, "MultipleLines": ["No", "No phone service", "Yes"],
           "InternetService": ["DSL", "Fiber optic", "No"], "OnlineSecurity": net, "OnlineBackup": net,
           "DeviceProtection": net, "TechSupport": net, "StreamingTV": net, "StreamingMovies": net,
           "Contract": ["Month-to-month", "One year", "Two year"], "PaperlessBilling": evet,
           "PaymentMethod": ["Bank transfer (automatic)", "Credit card (automatic)",
                             "Electronic check", "Mailed check"]}
st.write("Değerleri tabloda değiştirebilirsiniz.")
ayar = dict(zip(secenek, map(lambda v: st.column_config.SelectboxColumn(options=v), secenek.values())))
x = st.data_editor(pd.DataFrame([ornek]), column_config=ayar, hide_index=True, key=proje)
if st.button("Tahmin et"):
    model = joblib.load(M / dosya)
    y = model.predict(x)[0]
    st.success("Sonuç: " + ("Müşteri ayrılabilir" if y == 1 else "Müşteri kalır"))
