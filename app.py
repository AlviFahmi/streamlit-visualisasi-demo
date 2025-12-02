import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Judul aplikasi
st.title('📊 Aplikasi Visualisasi Data Sederhana dengan Streamlit by Muchammad Alvi Nur Fahmi')
st.markdown('---')

# Membuat data dummy
@st.cache_data
def load_data():
    data = pd.DataFrame({
        'Kategori': ['A', 'B', 'C', 'D', 'E'],
        'Nilai': np.random.randint(10, 100, 5),
        'Waktu_Akses': pd.to_datetime(['2025-01-01', '2025-01-02', '2025-01-03', '2025-01-04', '2025-01-05'])
    })
    return data

df = load_data()

## Tampilkan Dataframe
st.header('Tabel Data Mentah')
st.dataframe(df)

st.markdown('---')

## Buat Visualisasi (Grafik Batang)
st.header('Visualisasi Data (Grafik Batang)')

# Membuat figur Matplotlib
fig, ax = plt.subplots()

# Membuat grafik batang
ax.bar(df['Kategori'], df['Nilai'], color=['skyblue', 'lightcoral', 'lightgreen', 'gold', 'violet'])

# Menambahkan judul dan label
ax.set_title('Perbandingan Nilai Antar Kategori')
ax.set_xlabel('Kategori')
ax.set_ylabel('Nilai')
ax.grid(axis='y', linestyle='--')

# Menampilkan grafik di Streamlit
st.pyplot(fig)

st.markdown('---')

## Sidebar dan Interaktivitas
st.sidebar.header('Pengaturan')
# Contoh elemen interaktif: menampilkan rata-rata
if st.sidebar.checkbox('Tampilkan Rata-Rata Nilai'):
    rata_rata = df['Nilai'].mean()
    st.sidebar.metric(label="Rata-Rata Nilai", value=f"{rata_rata:.2f}")
    
# Contoh slider untuk filter (meskipun data kecil)
min_nilai = st.sidebar.slider('Filter Nilai Minimum', min_value=0, max_value=100, value=20)
df_filtered = df[df['Nilai'] >= min_nilai]

st.header(f'Data Setelah Filter (Nilai >= {min_nilai})')

st.dataframe(df_filtered)
