# 💰 Analisis Data Keuangan Sederhana

Analisis tren pendapatan, pengeluaran, dan tabungan bulanan menggunakan Python. Proyek ini mensimulasikan bagaimana data transaksi keuangan pribadi/rumah tangga dapat diolah menjadi insight yang actionable untuk pengambilan keputusan finansial.

> **Catatan:** Dataset yang digunakan adalah data **dummy/sintetis** yang dibuat untuk keperluan simulasi dan pembelajaran analisis data.

## 🎯 Tujuan
- Mengukur tren pendapatan vs pengeluaran dari waktu ke waktu
- Menghitung saldo/tabungan bersih tiap bulan
- Mengidentifikasi kategori pengeluaran yang paling dominan

## 🛠️ Tools
- Python
- Pandas — manipulasi & agregasi data
- Matplotlib & Seaborn — visualisasi

## 📊 Dataset
`data/transaksi_bulanan.csv` — 186 baris transaksi selama 24 bulan (Jan 2024 – Des 2025)

| Kolom | Deskripsi |
|---|---|
| `id_transaksi` | ID unik transaksi |
| `tanggal` / `bulan` | Tanggal dan periode bulan |
| `tipe` | Pendapatan / Pengeluaran |
| `kategori` | Gaji, Bonus, Makanan, Tagihan, dsb. |
| `jumlah` | Nominal transaksi (Rupiah) |

## 📈 Hasil Analisis Utama

| Metrik | Nilai |
|---|---|
| Total Pendapatan (24 bulan) | Rp 203.983.000 |
| Total Pengeluaran (24 bulan) | Rp 134.250.000 |
| Total Saldo Bersih | Rp 69.733.000 |
| Rata-rata Saving Rate/Bulan | 33,6% |
| Kategori Pengeluaran Terbesar | Makanan (Rp 44.084.000) |

### Tren Pendapatan vs Pengeluaran
![Tren Pendapatan vs Pengeluaran](charts/01_tren_pendapatan_pengeluaran.png)

### Komposisi Pengeluaran per Kategori
![Komposisi Pengeluaran](charts/03_komposisi_pengeluaran.png)

## 💡 Insight
- Rata-rata saving rate 33,6% tergolong sehat.
- Kategori **Makanan** dan **Tagihan** menyumbang ±54% dari total pengeluaran — prioritas utama untuk efisiensi anggaran.
- Pengeluaran menunjukkan tren naik perlahan tiap bulan (indikasi inflasi kecil).

## 🚀 Cara Menjalankan
```bash
pip install pandas matplotlib seaborn
python generate_data.py   # generate dataset dummy
python analysis.py        # jalankan analisis & buat chart
```
Atau buka `analisis_keuangan.ipynb` di Jupyter Notebook untuk melihat analisis step-by-step beserta hasilnya.

## 📁 Struktur Folder
```
project1_keuangan/
├── data/transaksi_bulanan.csv
├── generate_data.py
├── analysis.py
├── analisis_keuangan.ipynb
├── charts/
└── Laporan_Analisis_Keuangan.docx
```
