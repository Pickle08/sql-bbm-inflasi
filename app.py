import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(page_title="Analisis BBM & Inflasi", layout="wide")

# 1. Fungsi ambil data tren BBM
def ambil_data_bbm():
    conn = sqlite3.connect('bbm_inflasi.db')
    query = """
    SELECT 
        strftime('%Y', f.tanggal_berlaku) AS Tahun,
        d.nama_bbm AS [Jenis BBM],
        AVG(f.harga_per_liter) AS [Harga Rata-rata]
    FROM fact_harga_bbm f
    INNER JOIN dim_bbm d ON f.bbm_id = d.bbm_id
    GROUP BY Tahun, [Jenis BBM]
    ORDER BY Tahun ASC;
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

# 2. Fungsi baru untuk ambil data korelasi inflasi
def ambil_data_korelasi():
    conn = sqlite3.connect('bbm_inflasi.db')
    query = """
    SELECT 
        strftime('%Y', f.tanggal_berlaku) AS Tahun,
        d.nama_bbm AS [Jenis BBM],
        AVG(f.harga_per_liter) AS [Harga Rata-rata],
        inf.tingkat_inflasi_persen AS [Inflasi (%)]
    FROM fact_harga_bbm f
    INNER JOIN dim_bbm d ON f.bbm_id = d.bbm_id
    INNER JOIN fact_inflasi inf ON CAST(strftime('%Y', f.tanggal_berlaku) AS INTEGER) = inf.tahun
    WHERE d.nama_bbm = 'Pertalite'
    GROUP BY Tahun
    ORDER BY Tahun ASC;
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

st.title("⛽ Analisis Harga BBM & Inflasi Indonesia (SQLite Backend)")

# Load semua data dari database
df_tren = ambil_data_bbm()
df_korelasi = ambil_data_korelasi()

# Membuat navigasi tab agar UI dashboard rapi
tab1, tab2 = st.tabs(["📈 Tren Harga BBM", "📊 Korelasi dengan Inflasi"])

with tab1:
    st.subheader("Tren Harga BBM dari Tahun ke Tahun")
    st.line_chart(
        data=df_tren, 
        x='Tahun', 
        y='Harga Rata-rata', 
        color='Jenis BBM',
        use_container_width=True
    )
    st.subheader("Data Mentah - Tabel Harga BBM")
    st.dataframe(df_tren, use_container_width=True)

with tab2:
    st.subheader("Dampak Kenaikan Pertalite Terhadap Inflasi Nasional")
    st.markdown("Analisis ini membandingkan rata-rata harga Pertalite dengan tingkat inflasi di tahun yang sama.")
    
    # Menampilkan chart korelasi barchart/linechart gabungan (Streamlit native)
    # Kita tampilkan tabel analisisnya dulu agar insight langsung terbaca
    st.dataframe(df_korelasi, use_container_width=True)
    
    # Visualisasi tren inflasi vs harga
    st.line_chart(
        data=df_korelasi,
        x='Tahun',
        y='Inflasi (%)',
        use_container_width=True
    )