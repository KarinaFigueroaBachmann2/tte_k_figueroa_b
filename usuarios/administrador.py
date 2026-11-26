import streamlit as st
import pandas as pd
import plotly.express as px

from servicios.servicio_ordenes import obtener_ordenes
from servicios.calculos import formato_pesos


def mostrar_vista_administrador():

    st.success("Perfil Administrador")

    ordenes = obtener_ordenes()

    if len(ordenes) == 0:

        st.warning("No existen órdenes registradas")
        return

    df = pd.DataFrame(ordenes)

    nombres_recetas = {
        1: "Arroz con Pollo y Ensalada",
        2: "Carne Molida con Papas",
        3: "Tallarines con Salsa de Tomate",
        4: "Tortilla de Papas y Cebolla",
        5: "Pollo Salteado con Verduras",
        6: "Charquicán Simple",
        7: "Fideos con Huevo y Tomate",
        8: "Carne Molida con Arroz y Ensalada",
        9: "Papas Cocidas con Huevo y Lechuga",
        10: "Arroz Graneado con Huevo y Cebolla"
    }

    df["nombre_receta"] = df["receta_id"].map(
        nombres_recetas
    )

    st.subheader("Indicadores")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Servicios",
            len(df)
        )

    with col2:
        st.metric(
            "Costo Total",
            formato_pesos(
                df["costo_total"].sum()
            )
        )

    with col3:
        st.metric(
            "Pérdida por Merma",
            formato_pesos(
                df["perdida_merma"].sum()
            )
        )

    with col4:

        ventas = (
            df["precio_venta"]
            * df["comensales"]
        ).sum()

        st.metric(
            "Ventas Proyectadas",
            formato_pesos(ventas)
        )

    st.subheader("Filtrar por menú")

    filtro_receta = st.selectbox(
        "Seleccione una receta",
        ["Todas"] +
        sorted(
            df["nombre_receta"]
            .dropna()
            .unique()
        )
    )

    df_filtrado = df.copy()

    if filtro_receta != "Todas":

        df_filtrado = df[
            df["nombre_receta"]
            == filtro_receta
        ]

    st.subheader("Historial de Órdenes")

    tabla = df_filtrado[
        [
            "nombre_receta",
            "comensales",
            "merma_fisica",
            "costo_total",
            "perdida_merma",
            "precio_venta",
            "fecha"
        ]
    ]

    tabla = tabla.rename(
        columns={
            "nombre_receta": "Menú",
            "comensales": "Comensales",
            "merma_fisica": "Merma Física",
            "costo_total": "Costo Total ($)",
            "perdida_merma": "Pérdida Merma ($)",
            "precio_venta": "Precio Venta ($)",
            "fecha": "Fecha"
        }
    )

    tabla["Fecha"] = pd.to_datetime(
        tabla["Fecha"]
    ).dt.strftime("%d-%m-%Y %H:%M")

    tabla["Costo Total ($)"] = tabla[
        "Costo Total ($)"
    ].apply(formato_pesos)

    tabla["Pérdida Merma ($)"] = tabla[
        "Pérdida Merma ($)"
    ].apply(formato_pesos)

    tabla["Precio Venta ($)"] = tabla[
        "Precio Venta ($)"
    ].apply(formato_pesos)

    st.dataframe(
        tabla,
        width="stretch",
        hide_index=True
    )

    st.subheader("Análisis de Costos y Mermas")

    grafico = (
        df_filtrado.groupby(
            "nombre_receta"
        )[
            [
                "costo_total",
                "perdida_merma"
            ]
        ]
        .sum()
        .reset_index()
    )

    grafico = grafico.melt(
        id_vars="nombre_receta",
        value_vars=[
            "costo_total",
            "perdida_merma"
        ],
        var_name="Tipo",
        value_name="Monto"
    )

    fig_menu = px.bar(
        grafico,
        x="nombre_receta",
        y="Monto",
        color="Tipo",
        barmode="group",
        color_discrete_map={
            "costo_total": "blue",
            "perdida_merma": "red"
        },
        labels={
            "nombre_receta": "Menú",
            "Monto": "Monto ($)"
        }
    )

    st.plotly_chart(
        fig_menu,
        width="stretch"
    )

