import os
from openpyxl import Workbook, load_workbook
from datetime import datetime

from modelos.auto import Auto
from modelos.moto import Moto


class ExcelManager:

    def __init__(self):
        # Crear carpeta datos si no existe
        os.makedirs("datos", exist_ok=True)

        self.ruta = "datos/vehiculos.xlsx"

        # Crear archivo si no existe
        if not os.path.exists(self.ruta):
            wb = Workbook()

            # HOJA INVENTARIO
            ws1 = wb.active
            ws1.title = "Inventario"
            ws1.append([
                "Tipo",
                "NumeroSerie",
                "Marca",
                "Modelo",
                "Anio",
                "Precio",
                "Cilindros_Moto"
            ])

            # HOJA VENTAS
            ws2 = wb.create_sheet("Ventas")
            ws2.append([
                "Tipo",
                "NumeroSerie",
                "Marca",
                "Modelo",
                "PrecioFinal",
                "Descuento",
                "Fecha"
            ])

            wb.save(self.ruta)

    # -------------------------
    # GUARDAR VEHÍCULO
    # -------------------------
    def guardar_auto(self, v):
        wb = load_workbook(self.ruta)
        ws = wb["Inventario"]

        tipo = type(v).__name__
        Cilindros_Moto = ""

        # Si es moto guardamos cilindrada
        if tipo == "Moto":
            Cilindros_Moto = v._Moto__cilindrada

        ws.append([
            tipo,
            v.get_numero_serie(),
            v.get_marca(),
            v.get_modelo(),
            v.get_anio(),
            v.get_precio(),
            Cilindros_Moto
        ])

        wb.save(self.ruta)

    # -------------------------
    # CARGAR INVENTARIO
    # -------------------------
    def cargar(self):
        wb = load_workbook(self.ruta)
        ws = wb["Inventario"]

        lista = []

        for row in ws.iter_rows(min_row=2, values_only=True):
            tipo, ns, marca, modelo, anio, precio, Cilindros_Moto = row

            if tipo == "Auto":
                lista.append(Auto(ns, marca, modelo, anio, precio))

            elif tipo == "Moto":
                lista.append(Moto(ns, marca, modelo, anio, precio, Cilindros_Moto))

        return lista

    # -------------------------
    # ELIMINAR VEHÍCULO
    # -------------------------
    def eliminar(self, numero_serie):
        wb = load_workbook(self.ruta)
        ws = wb["Inventario"]

        for i, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[1].value == numero_serie:
                ws.delete_rows(i)
                break

        wb.save(self.ruta)

    # -------------------------
    # GUARDAR VENTA
    # -------------------------
    def guardar_venta(self, v, precio_final, descuento):
        wb = load_workbook(self.ruta)
        ws = wb["Ventas"]

        ws.append([
            type(v).__name__,
            v.get_numero_serie(),
            v.get_marca(),
            v.get_modelo(),
            precio_final,
            descuento,
            datetime.now().strftime("%d/%m/%Y")
        ])

        wb.save(self.ruta)