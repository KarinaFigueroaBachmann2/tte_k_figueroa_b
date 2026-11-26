from base_datos.conexion import supabase


def obtener_ingredientes_receta(receta_id):

    respuesta = (
        supabase
        .table("receta_ingredientes")
        .select("""
            cantidad_base,
            ingredientes (
                nombre,
                costo,
                rendimiento
            )
        """)
        .eq("receta_id", receta_id)
        .execute()
    )

    ingredientes = []

    for fila in respuesta.data:

        ingredientes.append({
            "nombre": fila["ingredientes"]["nombre"],
            "costo": fila["ingredientes"]["costo"],
            "rendimiento": fila["ingredientes"]["rendimiento"],
            "cantidad_base": fila["cantidad_base"]
        })

    return ingredientes
