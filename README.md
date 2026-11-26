# Analisis Kualitas Wine Reds — Streamlit

Aplikasi web sederhana untuk tugas Machine Learning: membaca dataset `wineQualityReds.csv`, menampilkan 10 data pertama, dan memvisualisasikan distribusi data kualitas wine, kadar alkohol, pH, serta rata-rata alkohol.

## File utama
- `app.py` — aplikasi Streamlit (entrypoint saat deploy)
- `wineQualityReds.csv` — dataset 1.599 baris dan 13 kolom
- `requirements.txt` — daftar dependensi untuk Streamlit Community Cloud

## Menjalankan di laptop

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Buka `http://localhost:8501`.

## Menjadikan online
1. Buat repository GitHub, misalnya `wine-quality-streamlit` (pilih **Public**).
2. Unggah **isi folder ini** secara terpisah ke root repository, bukan file ZIP saja.
3. Buka https://share.streamlit.io/ dan login menggunakan akun GitHub.
4. Pilih **Create app** > **Yup, I have an app**, lalu pilih repository.
5. Branch: `main`; Main file path/entrypoint: `app.py`.
6. Klik **Deploy**. Bagikan URL unik yang berakhiran `.streamlit.app`.

Panduan resmi: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

### Catatan
Aplikasi ini menampilkan data dan grafik. **Belum ada pelatihan model atau prediksi machine learning**. Jangan mengunggah folder `.venv`, file pribadi, token, atau password ke GitHub.
