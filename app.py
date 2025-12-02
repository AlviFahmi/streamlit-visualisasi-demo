import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import random # Tambahkan untuk variasi data yang lebih baik

# Judul aplikasi
st.title('📈 Visualisasi Data Layanan SComp Gondanglegi')
st.subheader('Analisis Jumlah Pelanggan Berdasarkan Kategori Layanan')
st.markdown('---')

# --- DATA BARU (Simulasi Jumlah Pelanggan) ---
@st.cache_data
def load_service_data():
    kategori_layanan = ['Komputer', 'Laptop', 'Printer', 'CCTV']
    # Menggunakan random untuk simulasi jumlah pelanggan (misalnya, dalam 1 bulan)
    data_layanan = pd.DataFrame({
        'Kategori Layanan': kategori_layanan,
        # Jumlah Pelanggan (dibuat bervariasi)
        'Jumlah Pelanggan': [
            random.randint(60, 120),  # Komputer cenderung tinggi
            random.randint(90, 150),  # Laptop cenderung tertinggi
            random.randint(20, 50),   # Printer cenderung sedang
            random.randint(10, 30)    # CCTV cenderung rendah
        ]
    })
    return data_layanan

df_service = load_service_data()

# --- TAMPILAN DATAFRAME BARU ---
st.header('Tabel Data Jumlah Pelanggan per Kategori')
st.dataframe(df_service.style.format({'Jumlah Pelanggan': '{:,}'}), use_container_width=True)

st.markdown('---')

# --- VISUALISASI BARU (Grafik Batang) ---
st.header('Distribusi Pelanggan Berdasarkan Kategori Layanan')

# Membuat figur Matplotlib
fig, ax = plt.subplots(figsize=(8, 5))

# Membuat grafik batang dengan data layanan
bars = ax.bar(
    df_service['Kategori Layanan'], 
    df_service['Jumlah Pelanggan'], 
    color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'] # Warna yang berbeda untuk setiap kategori
)

# Menambahkan label nilai di atas setiap batang
for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2.0, yval + 3, int(yval), ha='center', va='bottom', fontsize=10)

# Menambahkan judul dan label
ax.set_title('Jumlah Pelanggan Servis per Kategori', fontsize=14)
ax.set_xlabel('Kategori Layanan')
ax.set_ylabel('Jumlah Pelanggan')
# Mengatur batas y agar label tidak terpotong
ax.set_ylim(0, df_service['Jumlah Pelanggan'].max() * 1.2) 
ax.grid(axis='y', linestyle='--', alpha=0.7)

# Menampilkan grafik di Streamlit
st.pyplot(fig)

st.markdown('---')

# --- SIDEBAR DAN INTERAKTIVITAS BARU ---
st.sidebar.header('Ringkasan & Filter Data')

# 1. Total Pelanggan Keseluruhan (Metric)
total_pelanggan = df_service['Jumlah Pelanggan'].sum()
st.sidebar.metric(
    label="Total Semua Pelanggan Servis", 
    value=f"{total_pelanggan:,} Orang"
)

# 2. Filter (Slider)
st.sidebar.markdown('### Filter Jumlah Pelanggan')
max_pelanggan = df_service['Jumlah Pelanggan'].max()
filter_min_pelanggan = st.sidebar.slider(
    'Tampilkan Kategori dengan Pelanggan Minimal:', 
    min_value=0, 
    max_value=max_pelanggan, 
    value=20 # Nilai default
)

df_filtered_service = df_service[df_service['Jumlah Pelanggan'] >= filter_min_pelanggan]

st.header(f'Kategori Layanan dengan Pelanggan ≥ {filter_min_pelanggan} Orang')
if df_filtered_service.empty:
    st.warning('Tidak ada kategori layanan yang memenuhi kriteria filter ini.')
else:
    st.dataframe(df_filtered_service, hide_index=True, use_container_width=True)

# Keterangan
st.caption('Data di atas adalah data simulasi bulanan SComp Gondanglegi.')
