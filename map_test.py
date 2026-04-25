import streamlit as st
import folium
from streamlit_folium import st_folium

m = folium.Map(location=[17.3850, 78.4867], zoom_start=10, tiles="OpenStreetMap")
st_folium(m, key="test_map")