import streamlit as st 
import folium 
from streamlit_folium import st_folium

# Title 
st.title("Contoh Integrasi Folium + Streamlit")

# Title peta Indonesia 
center_lat = -2.5489 
center_lon = 118.0149

# Buat Peta Folium
m = folium.Map(location=[center_lat, center_lon], zoom_start=5)

# Tampilkan di Streanlit 
st_folium(m, width=700, height= 500)