
import streamlit as st
import pandas as pd

st.title("🏠 Kalkulator Pendapatan Kost")
st.write("Aplikasi sederhana untuk menghitung pendapatan kost.")

st.divider()

# Input data
nama_kost = st.text_input("Nama Kost", "Kost Nurul Fikri")

jumlah_kamar = st.number_input(
    "Jumlah Kamar",
    min_value=1,
    value=10
)

kamar_terisi = st.number_input(
    "Kamar Terisi",
    min_value=0,
    max_value=int(jumlah_kamar),
    value=5
)

harga_sewa = st.number_input(
    "Harga Sewa Per Kamar (Rp)",
    min_value=0,
    value=500000,
    step=50000
)

# Tombol hitung
if st.button("Hitung Pendapatan"):

    kamar_kosong = jumlah_kamar - kamar_terisi
    pendapatan = kamar_terisi * harga_sewa
    potensi = jumlah_kamar * harga_sewa

    st.divider()
    st.subheader("📊 Hasil Perhitungan")

    st.write("Nama Kost:", nama_kost)
    st.write("Jumlah Kamar:", jumlah_kamar)
    st.write("Kamar Terisi:", kamar_terisi)
    st.write("Kamar Kosong:", kamar_kosong)

    st.success(
        f"Total Pendapatan: Rp {pendapatan:,.0f}"
    )

    st.info(
        f"Potensi Pendapatan: Rp {potensi:,.0f}"
    )

    # Data diagram
    data = pd.DataFrame({
        "Kategori": ["Kamar Terisi", "Kamar Kosong"],
        "Jumlah": [kamar_terisi, kamar_kosong],
        "Pendapatan": [
            pendapatan,
            0
        ]
    })

    st.divider()

    # Diagram batang
    st.subheader("📊 Diagram Batang")
    st.bar_chart(
        data,
        x="Kategori",
        y="Jumlah"
    )

    # Diagram garis
    st.subheader("📈 Diagram Garis")
    st.line_chart(
        data,
        x="Kategori",
        y="Pendapatan"
    )

    st.caption("Diagram menunjukkan jumlah kamar dan pendapatan kost.")
