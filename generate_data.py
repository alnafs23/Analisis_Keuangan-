"""
Generate dummy dataset: Transaksi Keuangan Bulanan (24 bulan)
Kategori pendapatan: Gaji, Bonus, Investasi
Kategori pengeluaran: Makanan, Transportasi, Hiburan, Tagihan, Belanja, Kesehatan
"""
import pandas as pd
import numpy as np

np.random.seed(42)

months = pd.date_range(start="2024-01-01", periods=24, freq="MS")

income_categories = ["Gaji", "Bonus", "Investasi"]
expense_categories = ["Makanan", "Transportasi", "Hiburan", "Tagihan", "Belanja", "Kesehatan"]

rows = []
tx_id = 1
for m in months:
    # Pendapatan
    gaji = np.random.normal(8000000, 200000)
    rows.append([tx_id, m, "Pendapatan", "Gaji", round(gaji, -3)])
    tx_id += 1

    if np.random.rand() < 0.25:  # bonus tidak setiap bulan
        bonus = np.random.normal(1500000, 500000)
        rows.append([tx_id, m, "Pendapatan", "Bonus", round(max(bonus, 0), -3)])
        tx_id += 1

    if np.random.rand() < 0.4:  # investasi tidak selalu ada
        inv = np.random.normal(300000, 150000)
        rows.append([tx_id, m, "Pendapatan", "Investasi", round(max(inv, 0), -3)])
        tx_id += 1

    # Pengeluaran per kategori
    base_expense = {
        "Makanan": 1800000,
        "Transportasi": 700000,
        "Hiburan": 500000,
        "Tagihan": 1200000,
        "Belanja": 900000,
        "Kesehatan": 400000,
    }
    # tambahkan tren naik sedikit tiap bulan (inflasi kecil) + noise
    idx = list(months).index(m)
    for cat, base in base_expense.items():
        trend = base * (1 + 0.01 * idx / 12)
        noise = np.random.normal(0, base * 0.15)
        amount = max(trend + noise, 50000)
        rows.append([tx_id, m, "Pengeluaran", cat, round(amount, -3)])
        tx_id += 1

df = pd.DataFrame(rows, columns=["id_transaksi", "tanggal", "tipe", "kategori", "jumlah"])
df["bulan"] = df["tanggal"].dt.strftime("%Y-%m")
df = df[["id_transaksi", "tanggal", "bulan", "tipe", "kategori", "jumlah"]]

df.to_csv("/home/claude/portfolio/project1_keuangan/data/transaksi_bulanan.csv", index=False)
print(df.head(10))
print(f"\nTotal baris: {len(df)}")
