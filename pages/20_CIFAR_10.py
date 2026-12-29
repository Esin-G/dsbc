# CIFAR-10 (Görüntü Sınıflandırma)

import warnings
from pathlib import Path

import numpy as np
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('CIFAR-10')
st.caption('Görüntü Sınıflandırma')

# Uygulama
import keras
from PIL import Image, ImageOps
dosya, boyut, mod = "cifar10_cnn.keras", 32, "RGB"
siniflar = ["Uçak", "Otomobil", "Kuş", "Kedi", "Geyik", "Köpek", "Kurbağa", "At", "Gemi", "Kamyon"]
yuklenen = st.file_uploader("Görüntü yükleyin", type=["png", "jpg", "jpeg"])
ters = mod == "L" and st.checkbox("Renkleri ters çevir (açık zeminli görüntüler için)", value=True)
if yuklenen is not None:
    resim = Image.open(yuklenen).convert(mod)
    st.image(resim, width=200)
    kucuk = resim.resize((boyut, boyut))
    if ters:
        kucuk = ImageOps.invert(kucuk)
    x = np.asarray(kucuk, dtype="float32").reshape(1, boyut, boyut, -1) / 255.0
    p = keras.models.load_model(M / dosya).predict(x, verbose=0)[0]
    st.success(f"Tahmin: {siniflar[p.argmax()]} ({p.max():.2f})")
