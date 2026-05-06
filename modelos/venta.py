class Venta:

    def __init__(self, descuento):
        self.__descuento = float(descuento)

    # CALCULAR PRECIO FINAL
    def calcular_precio_final(self, precio):
        precio = float(precio)

        # aplicar descuento
        final = precio - (precio * self.__descuento / 100)

        return round(final, 2)