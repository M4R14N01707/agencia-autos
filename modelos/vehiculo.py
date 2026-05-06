from abc import ABC, abstractmethod

class Vehiculo(ABC):
    def __init__(self, precio):
        self.__precio = precio

    def get_precio(self):
        return self.__precio

    def set_precio(self, precio):
        if precio > 0:
            self.__precio = precio

    @abstractmethod
    def calcular_precio(self):
        pass