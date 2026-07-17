"""
Proyek: Analisis Data Keuangan Sederhana
Tujuan: Menganalisis tren pendapatan & pengeluaran bulanan, menghitung saldo/tabungan,
        dan mengidentifikasi kategori pengeluaran terbesar.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# 1. Load data
df = pd.read_csv("data/transaksi_bulanan.csv", parse_dates=["tanggal"])

# 2. Ringkasan bulanan: total pendapatan vs pengeluaran
monthly = df.groupby(["bulan", "tipe"])["jumlah"].sum().unstack(fill_value=0)
monthly["saldo"] = monthly.get("Pendapatan", 0) - monthly.get("Pengeluaran", 0)
monthly["saving_rate_%"] = (monthly["saldo"] / monthly["Pendapatan"] * 100).round(1)

print("=== Ringkasan Bulanan (5 bulan pertama) ===")
print(monthly.head())

# 3. Kategori pengeluaran terbesar (total 24 bulan)
expense_by_cat = (
    df[df["tipe"] == "Pengeluaran"]
    .groupby("kategori")["jumlah"]
    .sum()
    .sort_values(ascending=False)
)
print("\n=== Total Pengeluaran per Kategori ===")
print(expense_by_cat)

# 4. Rata-rata saving rate
print(f"\nRata-rata saving rate: {monthly['saving_rate_%'].mean():.1f}%")

# ============ VISUALISASI ============

# Chart 1: Tren Pendapatan vs Pengeluaran per bulan
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(monthly.index, monthly["Pendapatan"], marker="o", label="Pendapatan", color="#2E7D32", linewidth=2)
ax.plot(monthly.index, monthly["Pengeluaran"], marker="o", label="Pengeluaran", color="#C62828", linewidth=2)
ax.fill_between(range(len(monthly)), monthly["Pendapatan"], monthly["Pengeluaran"],
                 where=(monthly["Pendapatan"] >= monthly["Pengeluaran"]),
                 color="#2E7D32", alpha=0.1)
ax.set_title("Tren Pendapatan vs Pengeluaran Bulanan (2024-2025)", fontsize=13, fontweight="bold")
ax.set_xlabel("Bulan")
ax.set_ylabel("Jumlah (Rp)")
ax.legend()
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/01_tren_pendapatan_pengeluaran.png", dpi=150)
plt.close()

# Chart 2: Saldo/Tabungan bulanan (bar chart)
fig, ax = plt.subplots(figsize=(11, 5))
colors = ["#2E7D32" if v >= 0 else "#C62828" for v in monthly["saldo"]]
ax.bar(monthly.index, monthly["saldo"], color=colors)
ax.axhline(0, color="black", linewidth=0.8)
ax.set_title("Saldo (Tabungan) Bersih per Bulan", fontsize=13, fontweight="bold")
ax.set_xlabel("Bulan")
ax.set_ylabel("Saldo (Rp)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/02_saldo_bulanan.png", dpi=150)
plt.close()

# Chart 3: Komposisi pengeluaran per kategori (pie/donut)
fig, ax = plt.subplots(figsize=(7, 7))
colors_palette = sns.color_palette("Set2", len(expense_by_cat))
wedges, texts, autotexts = ax.pie(
    expense_by_cat.values,
    labels=expense_by_cat.index,
    autopct="%1.1f%%",
    colors=colors_palette,
    startangle=90,
    wedgeprops=dict(width=0.4)
)
ax.set_title("Komposisi Total Pengeluaran per Kategori", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("charts/03_komposisi_pengeluaran.png", dpi=150)
plt.close()

# Chart 4: Tren tiap kategori pengeluaran per bulan (stacked area)
pivot_exp = df[df["tipe"] == "Pengeluaran"].pivot_table(
    index="bulan", columns="kategori", values="jumlah", aggfunc="sum", fill_value=0
)
fig, ax = plt.subplots(figsize=(12, 6))
pivot_exp.plot.area(ax=ax, cmap="tab10", alpha=0.85)
ax.set_title("Tren Pengeluaran per Kategori per Bulan", fontsize=13, fontweight="bold")
ax.set_xlabel("Bulan (index)")
ax.set_ylabel("Jumlah (Rp)")
ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1))
plt.tight_layout()
plt.savefig("charts/04_tren_kategori_pengeluaran.png", dpi=150)
plt.close()

print("\nSemua chart berhasil disimpan di folder charts/")
