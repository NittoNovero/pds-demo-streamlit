import streamlit as st 
import pandas as pd 

st.title("Cek Judul dan Status SKP")

# 1. Membaca file Excel 
df = pd.read_excel("data_skp.xlsx")

# 2. Membuat kolom status(niali default: Lulus )
df["status"] = "Lulus"

# 3. Membuat Kolom status_judul(cek apakah judul kosong atau ada)
df["status_judul"] = df["JUDUL"].apply(
    lambda x: "JudulKosong" if pd.isnull(x) or x == "" else "Ada Judul"
)

# 4. Tampilkan isi dataframe di Streamlit 
st.subheader("Data SKP")
st.dataframe(df)