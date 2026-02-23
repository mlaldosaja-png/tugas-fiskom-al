import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==================================================
# KONFIGURASI HALAMAN
# ==================================================
st.set_page_config(page_title="Dashboard Nilai Siswa", layout="wide")
st.title("📊 Dashboard Mini Hasil Simulasi 50 Siswa")
st.markdown("Analisis data dari 20 soal")

# ==================================================
# LOAD DATA
# ==================================================
df = pd.read_excel("data_simulasi_50_siswa_20_soal.xlsx")

# Jika kolom pertama adalah nama siswa
if df.columns[0].lower() in ["nama", "nama_siswa"]:
    df_numeric = df.iloc[:, 1:]
else:
    df_numeric = df

# Hitung total dan rata-rata
df["Total Nilai"] = df_numeric.sum(axis=1)
df["Rata-rata"] = df_numeric.mean(axis=1)

# ==================================================
# KPI
# ==================================================
col1, col2, col3 = st.columns(3)

col1.metric("👥 Jumlah Siswa", len(df))
col2.metric("📈 Rata-rata Kelas", f"{df['Total Nilai'].mean():.2f}")
col3.metric("🏆 Nilai Tertinggi", df["Total Nilai"].max())

st.divider()

# ==================================================
# DISTRIBUSI NILAI
# ==================================================
st.subheader("Distribusi Total Nilai")

fig1, ax1 = plt.subplots()
sns.histplot(df["Total Nilai"], bins=10, kde=True, ax=ax1)
ax1.set_xlabel("Total Nilai")
st.pyplot(fig1)

# ==================================================
# TOP 5 SISWA
# ==================================================
st.subheader("🏆 Top 5 Siswa")

top5 = df.sort_values("Total Nilai", ascending=False).head(5)
st.dataframe(top5)

# ==================================================
# ANALISIS PER SOAL
# ==================================================
st.subheader("📚 Rata-rata Nilai per Soal")

mean_per_soal = df_numeric.mean()

fig2, ax2 = plt.subplots(figsize=(10,4))
ax2.bar(mean_per_soal.index, mean_per_soal.values)
ax2.set_ylabel("Rata-rata Skor")
ax2.set_xticklabels(mean_per_soal.index, rotation=45)
st.pyplot(fig2)

st.success("Dashboard Mini Berhasil Dibuat 🚀")