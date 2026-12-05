# Track C: Fraud Detection & Financial Wellness Copilot (Esin Agent)

## Kurulum ve Çalıştırma
1. Docker PostgreSQL başlatma:
   `docker run --name fraud_db -e POSTGRES_PASSWORD=1234 -p 5432:5432 --memory="512m" -d postgres`
2. Kütüphaneleri yükleme:
   `pip install -r requirements.txt`
3. Model eğitimi ve grafikler:
   `odev_finans_asistani.ipynb` dosyasını çalıştırın.
4. AI Ajan arayüzünü başlatma:
   `streamlit run app.py`