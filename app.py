
import streamlit as st
import pandas as pd
import time

# Configuración de la página
st.set_page_config(page_title="Central 911 - Bomberos", page_icon="🚒", layout="wide")

# Base de datos de códigos
codigos_bomberos = {
    "10-0": "Falsa Alarma", "10-1": "Incendio Estructural", "10-3": "Rescate Vehicular",
    "10-4": "Recibido", "10-12": "Apoyo Externo", "10-14": "Fallecido"
}

# --- BARRA LATERAL (SIDEBAR) ---
st.sidebar.header("Configuración de Radio")
estacion = st.sidebar.selectbox("Tu Estación:", ["Estación Central", "Sub-estación Norte", "Sub-estación Sur"])