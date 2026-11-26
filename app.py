# ============================================================
# PROYECTO: Sistema de Alimentación y Gestión de Mermas
#
# Alumna      : Teniente Karina Figueroa Bachmann
# Curso       : I CRIM / Sistemas de Armas
# Asignatura  : Programación Avanzada
# Fecha       : 26 NOV 2026
#
# Descripción:
# Sistema desarrollado en Python y Streamlit para la gestión
# de servicios de alimentación, cálculo de insumos,
# determinación de mermas, costos de operación y panel
# administrativo conectado a Supabase.
#
# Funcionalidades:
# - Autenticación por perfiles (Cocina y Administrador)
# - Registro de órdenes de alimentación
# - Cálculo automático de insumos requeridos
# - Cálculo de merma física y pérdida económica
# - Cálculo de costo por plato y precio de venta
# - Almacenamiento persistente en Supabase
# - Historial de órdenes
# - Indicadores de gestión (KPIs)
# - Visualización gráfica de costos y mermas
#
# Librerías utilizadas:
# - streamlit
# - pandas
# - plotly.express
# - math
# - supabase
#
# Base de Datos:
# - Supabase PostgreSQL
#
# ============================================================

import streamlit as st

from usuarios.cocina import mostrar_vista_cocina
from usuarios.administrador import mostrar_vista_administrador


st.set_page_config(
    page_title="Sistema de Alimentación",
    page_icon="🍽️",
    layout="wide"
)

st.title("🍽️ Sistema de Alimentación")

perfil = st.selectbox(
    "Seleccione su perfil",
    ["Cocina", "Administrador"]
)

clave = st.text_input(
    "Ingrese su contraseña",
    type="password"
)

if st.button("Ingresar"):

    if perfil == "Cocina" and clave == "cocina123":

        st.session_state["autenticado"] = True
        st.session_state["rol"] = "cocina"

    elif perfil == "Administrador" and clave == "admin123":

        st.session_state["autenticado"] = True
        st.session_state["rol"] = "administrador"

    else:

        st.error("Credenciales incorrectas")

if st.session_state.get("autenticado"):

    if st.session_state["rol"] == "cocina":

        mostrar_vista_cocina()

    elif st.session_state["rol"] == "administrador":

        mostrar_vista_administrador()
