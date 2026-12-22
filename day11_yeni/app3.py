import streamlit as st
from textblob import TextBlob

st.title("Metin Duygu Analizi Sentiment Analysis ")
text = st.text_input("Metninizi girin:")
if st.button("Analiz et"):
    polarity = TextBlob(text).sentiment.polarity
    if polarity>0.10:
        sentiment = "Pozitif"
    elif polarity<-0.10:
        sentiment = "Negatif"
    else:
        sentiment = "Nötr"
    st.write("Duygu analizi sonucu:", sentiment)