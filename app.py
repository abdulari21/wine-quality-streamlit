"""Aplikasi Streamlit untuk demo dan deployment Wine Quality Reds.

Sumber data: wineQualityReds.csv, berada di folder yang sama.
Pustaka eksternal: streamlit saja.
"""

import csv
from collections import Counter
from html import escape
from pathlib import Path
from statistics import mean

import streamlit as st

st.set_page_config(
    page_title="Wine Quality Reds | Kelompok Machine Learning",
    page_icon="📊",
    layout="wide",
)

DATA_FILE = Path(__file__).resolve().parent / "wineQualityReds.csv"

if not DATA_FILE.is_file():
    st.error("File wineQualityReds.csv belum ada. Simpan CSV bersama app.py.")
    st.stop()

with DATA_FILE.open(newline="", encoding="utf-8-sig") as file:
    data = list(csv.DictReader(file))

if not data:
    st.error("Dataset kosong. Periksa isi wineQualityReds.csv.")
    st.stop()

st.title("Analisis Kualitas Wine Merah")
st.caption("Praktikum Machine Learning • Pengenalan Streamlit dan pengolahan dataset")

halaman = st.sidebar.radio(
    "Pilih halaman",
    ["Beranda", "Tabel Data", "Grafik Batang"],
)
st.sidebar.caption("Data: Wine Quality Reds | 1.599 sampel")


def gambar_batang(judul, hasil, format_angka="jumlah"):
    """Menampilkan data numerik dalam bentuk batang Streamlit."""
    st.subheader(judul)
    maks = max(hasil.values(), default=0)
    for kategori, nilai in hasil.items():
        angka = f"{int(nilai):,} data" if format_angka == "jumlah" else f"{nilai:.2f}"
        st.write(f"**{kategori}:** {angka}")
        st.progress(float(nilai / maks) if maks else 0.0)


if halaman == "Beranda":
    st.header("Selamat Datang")
    st.write(
        "Aplikasi sederhana ini dibuat menggunakan Python dan Streamlit "
        "untuk membaca, menampilkan, serta mengeksplorasi data kualitas wine merah."
    )
    a, b, c = st.columns(3)
    a.metric("Jumlah sampel", f"{len(data):,}")
    b.metric("Jumlah kolom CSV", len(data[0]))
    c.metric("Jumlah kategori quality", len(set(baris["quality"] for baris in data)))
    st.info(
        "Gunakan menu di samping: Tabel Data menampilkan 10 sampel pertama, "
        "sedangkan Grafik Batang menampilkan distribusi quality, alkohol, dan pH."
    )

elif halaman == "Tabel Data":
    st.header("10 Data Pertama")
    st.write("Cuplikan ini berasal langsung dari file CSV. Angka lain tetap ada di dataset.")
    kolom = ["fixed.acidity", "alcohol", "pH", "quality"]
    tabel = "| No | Fixed acidity | Alcohol | pH | Quality |\n"
    tabel += "|---:|---:|---:|---:|---:|\n"
    for no, baris in enumerate(data[:10], start=1):
        isi = [escape(str(baris.get(k, ""))) for k in kolom]
        tabel += f"| {no} | {' | '.join(isi)} |\n"
    st.markdown(tabel)
    st.caption("Dataset memuat 11 atribut fisikokimia, satu skor quality, dan satu kolom indeks.")

else:
    st.header("Grafik Batang Dataset")
    pilihan = st.selectbox(
        "Pilih grafik yang ingin ditampilkan",
        ["Distribusi kualitas wine", "Distribusi kadar alkohol", "Distribusi pH", "Rata-rata alkohol per quality"],
    )

    if pilihan == "Distribusi kualitas wine":
        jumlah = Counter(baris["quality"] for baris in data)
        hasil = {f"Quality {k}": jumlah[k] for k in sorted(jumlah, key=int)}
        gambar_batang("Jumlah Wine berdasarkan Skor Quality", hasil)
        st.caption("Quality 5 dan 6 merupakan kategori terbanyak pada dataset ini.")

    elif pilihan == "Distribusi kadar alkohol":
        alkohol = [float(baris["alcohol"]) for baris in data]
        hasil = {
            f"{i} sampai < {i + 1}%": sum(i <= a < i + 1 for a in alkohol)
            for i in range(8, 15)
        }
        gambar_batang("Jumlah Wine menurut Rentang Alkohol", hasil)
        st.caption("Setiap batang menghitung sampel dalam rentang alkohol 1%. Nilai terakhir <15%.")

    elif pilihan == "Distribusi pH":
        ph = [float(baris["pH"]) for baris in data]
        tepi = [2.5, 2.8, 3.1, 3.4, 3.7, 4.1]
        hasil = {
            f"{awal:.1f} sampai < {akhir:.1f}": sum(awal <= v < akhir for v in ph)
            for awal, akhir in zip(tepi[:-1], tepi[1:])
        }
        gambar_batang("Jumlah Wine menurut Rentang pH", hasil)
        st.caption("pH dikelompokkan ke dalam lima rentang agar lebih mudah dibandingkan.")

    else:
        skor = sorted(set(baris["quality"] for baris in data), key=int)
        hasil = {
            f"Quality {k}": mean(float(b["alcohol"]) for b in data if b["quality"] == k)
            for k in skor
        }
        gambar_batang("Rata-rata Alkohol pada Setiap Quality", hasil, format_angka="rata")
        st.caption("Rata-rata menunjukkan pola pada data, bukan hubungan sebab-akibat.")

    st.success("Grafik berhasil ditampilkan. Pilih grafik lain lewat kotak pilihan di atas.")
