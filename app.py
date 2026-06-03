import streamlit as st
import pandas as pd

# Configuración: Layout ancho para aprovechar toda la pantalla
st.set_page_config(layout="wide", page_title="Sistema Gestión Comercial")

# --- CSS para el estilo "Verde Profesional" ---
st.markdown("""
    <style>
    /* Fondo oscuro para el menú, estilo profesional */
    [data-testid="stSidebar"] { background-color: #f0f0f0; }
    /* Botones verdes estilo caja */
    .stButton>button { background-color: #2E8B57; color: white; border-radius: 2px; width: 100%; }
    /* Ajuste de tablas */
    .stTable { font-size: 12px; }
    </style>
    """, unsafe_allow_html=True)

# --- MENÚ SUPERIOR (Barra de tareas) ---
menu = st.sidebar.selectbox("Módulos", ["Punto de Venta", "Actualización Precios"])

if menu == "Punto de Venta":
    st.header("Terminal de Ventas - Caja 01")
    
    # --- Estructura de la pantalla (columnas) ---
    col_izq, col_der = st.columns([0.7, 0.3])
    
    with col_izq:
        st.text_input("Código de barras", placeholder="Escanear aquí...")
        # Tabla de carrito
        data = {'#': [1], 'Código': ['779008'], 'Descripción': ['LECHE ENTERA'], 'Precio': [10.00]}
        st.table(pd.DataFrame(data))
        
    with col_der:
        # Panel de totales estilo profesional
        st.metric(label="Total a Pagar", value="$ 122,50")
        st.button("F2 - Cobrar")
        st.button("F4 - Nueva Venta")
        
        # Botones de categorías (Grid de botones)
        st.markdown("---")
        cols_btn = st.columns(2)
        cols_btn[0].button("Almacén")
        cols_btn[1].button("Panadería")
        cols_btn[0].button("Fiambres")
        cols_btn[1].button("Verduras")

elif menu == "Actualización Precios":
    st.header("Actualización de Precios")
    # Filtros como en tu foto
    c1, c2, c3 = st.columns(3)
    c1.text_input("Proveedor")
    c2.text_input("Rubro")
    c3.button("Filtrar")
    
    # Tabla editable (el corazón de la edición de precios)
    df_precios = pd.DataFrame({'Descripción': ['ACRÍLICO', 'AEROSOL'], 'Costo': [25148, 19915], 'IVA': [21, 21]})
    st.data_editor(df_precios, use_container_width=True)