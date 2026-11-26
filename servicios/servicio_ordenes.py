from base_datos.conexion import supabase


def guardar_orden(
    receta_id,
    comensales,
    costo_total,
    perdida_merma,
    merma_fisica,
    precio_venta
):

    datos = {
        "receta_id": receta_id,
        "comensales": comensales,
        "costo_total": costo_total,
        "perdida_merma": perdida_merma,
        "merma_fisica": merma_fisica,
        "precio_venta": precio_venta
    }

    resultado = (
        supabase
        .table("ordenes")
        .insert(datos)
        .execute()
    )

    return resultado.data


def guardar_detalle_orden(
    orden_id,
    ingrediente_id,
    requerido,
    utilizado,
    merma,
    costo_merma
):
    datos = {
        "orden_id": orden_id,
        "ingrediente_id": ingrediente_id,
        "requerido": requerido,
        "utilizado": utilizado,
        "merma": merma,
        "costo_merma": costo_merma
    }

    return (
        supabase
        .table("detalle_orden")
        .insert(datos)
        .execute()
    )


def obtener_ordenes():

    resultado = (
        supabase
        .table("ordenes")
        .select("*")
        .order("id", desc=True)
        .execute()
    )

    return resultado.data

def obtener_detalle_orden():

    resultado = (
        supabase
        .table("detalle_orden")
        .select("""
            *,
            ingredientes(nombre,costo)
        """)
        .execute()
    )

    return resultado.data
