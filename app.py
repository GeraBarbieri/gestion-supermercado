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
    
    # 1. Creamos un DataFrame de ejemplo con tus columnas necesarias
    # Usamos valores con 2 decimales
    df_precios = pd.DataFrame({
        'Descripción': ['ACRÍLICO SUPER', 'AEROSOL'],
        'Costo Neto': [25148.27, 19915.12],
        'Desc (%)': [0.00, 0.00],
        'Flete ($)': [0.00, 0.00],
        'Margen (%)': [30.00, 30.00],
        'IVA (%)': [21.00, 21.00]
    })

    # 2. Editor de datos interactivo
    # Aquí puedes editar números con decimales en tiempo real
    edited_df = st.data_editor(df_precios, use_container_width=True)

    # 3. Lógica de cálculo automático
    # Esta función hace los cálculos fila por fila
    def calcular_precio(row):
        costo_desc = row['Costo Neto'] * (1 - row['Desc (%)'] / 100)
        costo_flete = costo_desc + row['Flete ($)']
        precio_final = costo_flete * (1 + row['IVA (%)'] / 100) * (1 + row['Margen (%)'] / 100)
        return round(precio_final, 2)

    edited_df['Precio Venta'] = edited_df.apply(calcular_precio, axis=1)

    # 4. Mostrar el resultado final calculado
    st.subheader("Precios de Venta Calculados")
    st.dataframe(edited_df[['Descripción', 'Precio Venta']], use_container_width=True)
    
    if st.button("Guardar Cambios en Base de Datos"):
        st.success("Precios actualizados correctamente.")