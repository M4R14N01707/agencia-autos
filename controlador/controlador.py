from modelos.auto import Auto
from modelos.moto import Moto
from modelos.inventario import Inventario
from modelos.venta import Venta
from datos.excel_manager import ExcelManager


class Controlador:
    def __init__(self):
        self.db = ExcelManager()
        self.inv = Inventario()

        # CARGAR DATOS DEL EXCEL
        vehiculos = self.db.cargar()
        for v in vehiculos:
            self.inv.agregar(v)

    # -------------------------
    # AGREGAR AUTO
    # -------------------------
    def agregar_auto(self, ns, marca, modelo, anio, precio):
        auto = Auto(ns, marca, modelo, anio, precio)
        self.inv.agregar(auto)
        self.db.guardar_auto(auto)

    # -------------------------
    # AGREGAR MOTO
    # -------------------------
    def agregar_moto(self, ns, marca, modelo, anio, precio, cilindrada):
        moto = Moto(ns, marca, modelo, anio, precio, cilindrada)
        self.inv.agregar(moto)
        self.db.guardar_auto(moto)

    # -------------------------
    # OBTENER TODOS
    # -------------------------
    def obtener(self):
        return self.inv.obtener_todos()

    # -------------------------
    # ELIMINAR
    # -------------------------
    def eliminar(self, numero_serie):
        self.inv.eliminar(numero_serie)
        self.db.eliminar(numero_serie)

    # -------------------------
    # VENDER
    # -------------------------
    def vender(self, numero_serie, descuento):
        vehiculo = self.inv.buscar(numero_serie)

        if vehiculo is None:
            return None

        venta = Venta(descuento)
        precio_final = venta.calcular_precio_final(
            vehiculo.get_precio()
        )

        # ELIMINAR DEL INVENTARIO
        self.inv.eliminar(numero_serie)
        self.db.eliminar(numero_serie)

        # GUARDAR VENTA
        self.db.guardar_venta(vehiculo, precio_final, descuento)

        return precio_final