import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Benim web sitem :balloon:")
df = pd.read_csv("data/prog_languages_data.csv")
fig = px.pie(df, values="Sum", names="lang")
st.plotly_chart(fig)
 
st.balloons()
df = pd.read_csv("data/iris.csv")
st.write(df)
st.area_chart(df)
st.line_chart(df)

st.write("Bu bir streamlit uygulamasıdır.")
st.slider("yaşınız:", 0, 100)
st.video("data/secret_of_success.mp4")
st.image("data/image_02.jpg")
st.success("bu bir başarı mesajıdır.")
st.error("hata")
st.audio("data/song.mp3")
st.text_input("adınız ve soyadınız:")
st.radio("cinsiyetiniz:", ["erkek", "kadın"])
st.selectbox("en sevdiğiniz renk:", ["kırmızı", "mavi", "yeşil"])

st.camera_input("fotoğrafınızı yükleyin:")
st.date_input("doğum tarihiniz:")
mesaj = st.text_area("mesajınız:", height=200)
st.divider()
st.write("girdiğiniz mesaj:", mesaj)
