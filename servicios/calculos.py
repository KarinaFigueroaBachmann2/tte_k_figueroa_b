import math


def calcular_factor(comensales):
    return comensales / 4


def calcular_unidades_necesarias(requerido, rendimiento):
    return math.ceil(requerido / rendimiento)


def calcular_merma(capacidad_comprada, requerido):
    return capacidad_comprada - requerido


def calcular_costo_merma(costo_producto, merma, rendimiento):
    return (costo_producto / rendimiento) * merma


def calcular_precio_venta(costo_por_plato):
    return costo_por_plato * 1.25


def calcular_cantidad_cocina(nombre, comensales):

    if nombre == "Arroz":
        return f"{comensales * 100:.0f} g"

    elif nombre == "Fideos":
        return f"{comensales * 250:.0f} g"

    elif nombre == "Aceite":
        return f"{comensales * 100:.0f} ml"

    elif nombre == "Pollo":
        return f"{comensales:.0f} unidades"

    elif nombre == "Papa":
        return f"{comensales:.0f} unidades"

    elif nombre == "Tomate":
        return f"{comensales:.0f} unidades"

    elif nombre == "Cebolla":
        return f"{comensales / 4:.2f} cebollas"

    elif nombre == "Lechuga":
        return f"{comensales / 10:.2f} lechugas"

    elif nombre == "Huevo":
        return f"{comensales / 12:.2f} empaques"

    elif nombre == "Carne molida":
        return f"{comensales / 4:.2f} paquetes"

    return "-"

def calcular_orden(ingredientes_receta, comensales):

    factor = calcular_factor(comensales)

    detalle = []

    costo_total = 0
    perdida_merma = 0
    merma_fisica = 0

    for ingrediente in ingredientes_receta:

        requerido = ingrediente["cantidad_base"] * factor

        unidades_compradas = calcular_unidades_necesarias(
            requerido,
            ingrediente["rendimiento"]
        )

        capacidad_comprada = (
            unidades_compradas * ingrediente["rendimiento"]
        )

        merma = calcular_merma(
            capacidad_comprada,
            requerido
        )

        costo_ingrediente = (
            unidades_compradas * ingrediente["costo"]
        )

        costo_merma = calcular_costo_merma(
            ingrediente["costo"],
            merma,
            ingrediente["rendimiento"]
        )

        costo_total += costo_ingrediente
        perdida_merma += costo_merma
        merma_fisica += merma

        detalle.append({
            "nombre": ingrediente["nombre"],
            "requerido": round(requerido, 2),
            "cantidad_cocina": calcular_cantidad_cocina(
                ingrediente["nombre"],
                comensales
            ),
            "comprado": unidades_compradas,
            "utilizado": round(requerido, 2),
            "merma": round(merma, 2),
            "costo_utilizado": round(costo_ingrediente, 2),
            "costo_merma": round(costo_merma, 2)
        })


    costo_por_plato = costo_total / comensales

    precio_venta = calcular_precio_venta(
        costo_por_plato
    )

    return {
        "detalle": detalle,
        "costo_total": round(costo_total),
        "perdida_merma": round(perdida_merma),
        "merma_fisica": round(merma_fisica, 2),
        "costo_por_plato": round(costo_por_plato),
        "precio_venta": round(precio_venta)
    }


def formato_pesos(valor):

    return "$" + format(
        round(valor),
        ","
    ).replace(",", ".")
