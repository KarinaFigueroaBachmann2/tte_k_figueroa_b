import streamlit as st

from servicios.servicio_recetas import obtener_ingredientes_receta
from servicios.calculos import calcular_orden
from servicios.servicio_ordenes import guardar_orden


def mostrar_vista_cocina():

    menus = {
        "Arroz con Pollo y Ensalada": 1,
        "Carne Molida con Papas": 2,
        "Tallarines con Salsa de Tomate": 3,
        "Tortilla de Papas y Cebolla": 4,
        "Pollo Salteado con Verduras": 5,
        "Charquicán Simple": 6,
        "Fideos con Huevo y Tomate": 7,
        "Carne Molida con Arroz y Ensalada": 8,
        "Papas Cocidas con Huevo y Lechuga": 9,
        "Arroz Graneado con Huevo y Cebolla": 10
    }

    st.success("Perfil Cocina")

    menu = st.selectbox(
        "Seleccione un menú",
        list(menus.keys())
    )

    comensales = st.number_input(
        "Cantidad de comensales",
        min_value=1,
        step=1
    )

    if st.button("Generar orden"):

        receta_id = menus[menu]

        ingredientes = obtener_ingredientes_receta(
            receta_id
        )

        resultado = calcular_orden(
            ingredientes,
            comensales
        )

        guardar_orden(
            receta_id=receta_id,
            comensales=comensales,
            costo_total=resultado["costo_total"],
            perdida_merma=resultado["perdida_merma"],
            merma_fisica=resultado["merma_fisica"],
            precio_venta=resultado["precio_venta"]
        )

        st.success(
            "Orden registrada correctamente"
        )

        st.subheader(
            "Orden de preparación"
        )

        for ingrediente in resultado["detalle"]:

            st.write(
                f"{ingrediente['nombre']} → "
                f"{ingrediente['cantidad_cocina']}"
            )
