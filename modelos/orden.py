class Orden:
    def __init__(
        self,
        id,
        receta_id,
        comensales,
        costo_total=0,
        perdida_merma=0,
        precio_venta=0
    ):
        self.id = id
        self.receta_id = receta_id
        self.comensales = comensales
        self.costo_total = costo_total
        self.perdida_merma = perdida_merma
        self.precio_venta = precio_venta

