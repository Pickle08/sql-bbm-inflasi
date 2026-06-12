# ⛽ Analisis Harga BBM & Inflasi Indonesia (SQLite Backend)

Dashboard interaktif yang dibangun menggunakan **Streamlit** untuk menganalisis pergerakan harga BBM dari tahun ke tahun di Indonesia dan korelasinya terhadap tingkat inflasi nasional. Project ini mengoptimalkan pemrosesan data dengan bermigrasi dari file CSV mentah ke relational database menggunakan **SQLite3**.

## 🚀 Fitur Utama

-   **Tren Harga BBM**: Visualisasi interaktif pergerakan harga Pertalite, Pertamax, dan Pertamax Turbo dari tahun ke tahun.
-   **Analisis Korelasi Inflasi**: Menyajikan data _insight_ gabungan antara kenaikan harga BBM (Pertalite) dengan lonjakan inflasi nasional pada tahun yang sama.
-   **Relational Database Backend**: Agregasi data dilakukan langsung di level database menggunakan SQL kueri sebelum disajikan ke UI.

## 🛠️ Tech Stack & Arsitektur

-   **Frontend / Dashboard**: Streamlit
-   **Data Backend**: SQLite3
-   **Data Manipulation**: Python & Pandas
-   **Database Architecture**: Star Schema Sederhana (Tabel Dimensi `dim_bbm` & Tabel Fakta `fact_harga_bbm`, `fact_inflasi`)

## 📊 Contoh SQL Query yang Digunakan

### Multi-Table JOIN untuk Analisis Korelasi:

```sql
SELECT
    strftime('%Y', f.tanggal_berlaku) AS Tahun,
    d.nama_bbm AS [Jenis BBM],
    AVG(f.harga_per_liter) AS [Harga Rata-rata],
    inf.tingkat_inflasi_persen AS [Inflasi (%)]
FROM fact_harga_bbm f
INNER JOIN dim_bbm d ON f.bbm_id = d.bbm_id
INNER JOIN fact_inflasi inf ON CAST(strftime('%Y', f.tanggal_berlaku) AS INTEGER) = inf.tahun
WHERE d.nama_bbm = 'Pertalite'
GROUP BY Tahun;
```

## 💻 Cara Menjalankan di Lokal

1. Clone repository ini:
   git clone [https://github.com/USER_GITHUB_LU/sql-bbm-inflasi.git](https://github.com/USER_GITHUB_LU/sql-bbm-inflasi.git)
   cd sql-bbm-inflasi

2. Install library yang dibutuhkan
   pip install streamlit pandas

3. Jalankan aplikasi
   streamlit run app.py
