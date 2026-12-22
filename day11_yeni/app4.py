import streamlit as st
from gtts import gTTS

st.title("Text to Speech")
text = st.text_input("Metninizi girin:")
if st.button("Seslendir"):
    tts = gTTS(text,lang='tr',slow=False)
    tts.save("output.mp3")
    ses=open('output.mp3','rb')
    st.audio(ses)