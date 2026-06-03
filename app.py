import streamlit as st
import pandas as pd
import os

# Configuración de página profesional
st.set_page_config(page_title="Sistema Gestión", layout="wide")

# Estilos (Tu color verde)
st.markdown("""<style>
    .stButton>button { background-color: #2E8B57; color: white; }
</style>""", unsafe_allow_html=True)

st.title("?? Sistema de Gestión Profesional")

menu = st.sidebar.radio("Navegación", ["Punto de Venta", "Productos"])

if menu == "Punto de Venta":
    st.header("Terminal de Venta")
    col1, col2 = st.columns([3, 1])
    with col1:
        st.text_input("Escanear código de barras...")
        # Aquí irá tu carrito
    with col2:
        st.metric("Total", "$ 0.00")
        st.button("F2 - Cobrar")

elif menu == "Productos":
    st.header("Gestión de Productos")
    # Tabla estilo Excel
    df = pd.DataFrame({'Cod': [123], 'Desc': ['Producto'], 'Precio': [100]})
    st.data_editor(df)