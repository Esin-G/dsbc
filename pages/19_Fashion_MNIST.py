# Fashion MNIST (Görüntü Sınıflandırma)

import warnings
from pathlib import Path

import numpy as np
import streamlit as st

warnings.filterwarnings("ignore")

# Model klasörü
M = Path(__file__).resolve().parent.parent / "models"

st.title('Fashion MNIST')
st.caption('Görüntü Sınıflandırma')

# Uygulama
import keras
from PIL import Image, ImageOps
dosya, boyut, mod = "fashion_mnist_cnn.keras", 28, "L"
siniflar = ["T-shirt", "Pantolon", "Kazak", "Elbise", "Kaban", "Sandalet", "Gömlek", "Spor Ayakkabı", "Çanta", "Bot"]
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
