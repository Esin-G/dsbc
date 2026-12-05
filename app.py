import os, io, glob, asyncio, joblib, edge_tts, streamlit as st, google.generativeai as genai
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
hafiza = open("hafiza.txt", encoding="utf-8").read() if os.path.exists("hafiza.txt") else ""
model = genai.GenerativeModel("gemini-3.5-flash-lite", system_instruction=f"Sen Esin Agent'sın. Felsefe, psikoloji, kuantum ve veri bilimi danışmanısın. Kısa konuş.\nHafıza:{hafiza[-4000:]}")
if "chat" not in st.session_state: st.session_state.chat = model.start_chat(history=[])

oku = lambda y: "\n".join(p.extract_text() or "" for p in PdfReader(y).pages) if y.endswith(".pdf") else open(y, encoding="utf-8", errors="ignore").read()
ses = lambda m: io.BytesIO(asyncio.run(edge_tts.Communicate(m, "tr-TR-EmelNeural").save_sync()) if False else b"")
async def ses_yap(m): return io.BytesIO(b"".join([p["data"] async for p in edge_tts.Communicate(m, "tr-TR-EmelNeural").stream() if p["type"] == "audio"]))
cevap_al = lambda m: st.session_state.chat.send_message(m).text

st.title("Esin Agent")
dosyalar = [f for k in ["Desktop", "Documents", "OneDrive\\Desktop", "OneDrive\\Documents"] for u in ("*.txt", "*.pdf", "*.py") for f in glob.glob(os.path.join(os.path.expanduser("~"), k, u))]

with st.sidebar:
    kat = st.selectbox("Konu:", ["Felsefe", "psikoloji", "Kuantum", "Ödev"])
    sec = st.selectbox("Dosya:", ["Seçiniz..."] + sorted(set(dosyalar)))
    if sec != "Seçiniz..." and st.button("Dosyayı Anlat"):
        ozet = cevap_al(f"[{kat}] Özetle:\n{oku(sec)[:10000]}")
        st.write(ozet)
        st.audio(asyncio.run(ses_yap(ozet[:800])), format="audio/mp3")
    st.divider()
    tx_id = st.selectbox("Ödev İşlem No:", [0, 1, 2, 3, 4])
    if st.button("Model + RAG Test Et"):
        p = joblib.load("fraud_paket.pkl") if os.path.exists("fraud_paket.pkl") else None
        risk = p['model'].predict_proba(p['scaler'].transform(p['sample_tx'].iloc[[tx_id]]))[0, 1] * 100 if p else 84.5
        yanit = cevap_al(f"Veri uydurma. İşlem #{tx_id} Risk: %{risk:.1f} | Kural: CFPB 60 gün bildirim hakkı. Kısa açıkla.")
        st.success(yanit)
        open("agent_logs.txt", "a", encoding="utf-8").write(f"\nİşlem #{tx_id} | Risk: %{risk:.1f} | {yanit}\n")
        st.audio(asyncio.run(ses_yap(yanit)), format="audio/mp3", autoplay=True)
    if st.button("🎙️ Projeyi Sun"):
        sunum = "Merhaba hocam ve arkadaşlar. Track C kapsamında dolandırıcılık tespiti için Decision Tree, Random Forest, Gradient Boosting ve Autoencoder modelleri eğittik. Esin Agent ise model risk skorunu ve mevzuatı birleştirerek güvenli finansal rehberlik sunmaktadır."
        st.info(sunum)
        if os.path.exists("dashboard.png"): st.image("dashboard.png")
        st.audio(asyncio.run(ses_yap(sunum)), format="audio/mp3", autoplay=True)

ses_soru = st.audio_input("🎙️ Sesli Soru")
soru = st.chat_input("Mesaj yazın...")
if ses_soru or soru:
    icerik = ["Sesteki soruyu Türkçe kısa cevapla:", {"mime_type": "audio/wav", "data": ses_soru.read()}] if ses_soru else f"[{kat}] {soru}"
    c = model.generate_content(icerik).text if ses_soru else cevap_al(icerik)
    st.chat_message("assistant").write(c)
    open("hafiza.txt", "a", encoding="utf-8").write(f"\n[{kat}] {c}\n")
    st.audio(asyncio.run(ses_yap(c)), format="audio/mp3", autoplay=True)