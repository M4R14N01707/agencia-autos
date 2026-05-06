class Inventario:
    def __init__(self):
        self.__vehiculos = []

    # AGREGAR VEHÍCULO (AUTO O MOTO)
    def agregar(self, vehiculo):
        self.__vehiculos.append(vehiculo)

    # ELIMINAR POR NÚMERO DE SERIE
    def eliminar(self, numero_serie):
        self.__vehiculos = [
            v for v in self.__vehiculos
            if v.get_numero_serie() != numero_serie
        ]

    # BUSCAR VEHÍCULO
    def buscar(self, numero_serie):
        for v in self.__vehiculos:
            if v.get_numero_serie() == numero_serie:
                return v
        return None

    # OBTENER TODOS
    def obtener_todos(self):
        return self.__vehiculos