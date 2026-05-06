from modelos.vehiculo import Vehiculo

class Moto(Vehiculo):
    def __init__(self, numero_serie, marca, modelo, anio, precio, cilindrada):
        super().__init__(precio)
        self.__numero_serie = numero_serie
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = int(anio)
        self.__cilindrada = int(cilindrada)

    def get_numero_serie(self):
        return self.__numero_serie

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_anio(self):
        return self.__anio

    def calcular_precio(self):
        if self.__cilindrada > 600:
            return self.get_precio() * 1.05
        return self.get_precio()

    def obtener_info(self):
        return (
            self.__numero_serie,
            self.__marca,
            self.__modelo,
            self.__anio,
            self.get_precio()
        )