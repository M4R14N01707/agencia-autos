import customtkinter as ctk
from tkinter import messagebox
from tkinter import ttk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class VentanaPrincipal:

    def __init__(self, root, controlador):
        self.root = root
        self.controlador = controlador

        self.root.title("Agencia de Vehículos")
        self.root.geometry("750x520")

        self.frame = None
        self.menu()

    # -------------------------
    # BASE
    # -------------------------
    def limpiar(self):
        if self.frame:
            self.frame.destroy()

    def contenedor(self):
        f = ctk.CTkFrame(self.root)
        f.pack(expand=True, fill="both", padx=20, pady=20)

        # CENTRAR TODO
        f.grid_columnconfigure(0, weight=1)
        f.grid_columnconfigure(1, weight=1)

        self.frame = f
        return f

    def boton(self, parent, texto, comando, fila):
        ctk.CTkButton(parent, text=texto, command=comando)\
            .grid(row=fila, column=0, columnspan=2, pady=10)

    def input(self, parent, texto, fila):
        ctk.CTkLabel(parent, text=texto)\
            .grid(row=fila, column=0, pady=5)

        e = ctk.CTkEntry(parent)
        e.grid(row=fila, column=1, pady=5)

        return e

    # -------------------------
    # MENÚ
    # -------------------------
    def menu(self):
        self.limpiar()
        f = self.contenedor()

        ctk.CTkLabel(
            f,
            text="AGENCIA DE VEHÍCULOS",
            font=("Arial", 26, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=30)

        self.boton(f, "Agregar Vehículo", self.agregar, 1)
        self.boton(f, "Inventario", self.inventario, 2)

    # -------------------------
    # AGREGAR
    # -------------------------
    def agregar(self):
        self.limpiar()
        f = self.contenedor()

        ctk.CTkLabel(
            f,
            text="Agregar Vehículo",
            font=("Arial", 18, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=10)

        self.serie = self.input(f, "Número Serie", 1)
        self.marca = self.input(f, "Marca", 2)
        self.modelo = self.input(f, "Modelo", 3)
        self.anio = self.input(f, "Año", 4)
        self.precio = self.input(f, "Precio", 5)
        self.cilindrada = self.input(f, "Cilindrada (solo moto)", 6)

        ctk.CTkButton(f, text="Guardar Auto",
                      command=self.guardar_auto)\
            .grid(row=7, column=0, pady=10)

        ctk.CTkButton(f, text="Guardar Moto",
                      command=self.guardar_moto)\
            .grid(row=7, column=1, pady=10)

        self.boton(f, "Volver", self.menu, 8)

    def guardar_auto(self):
        try:
            self.controlador.agregar_auto(
                self.serie.get(),
                self.marca.get(),
                self.modelo.get(),
                self.anio.get(),
                self.precio.get()
            )

            self.limpiar_campos()
            messagebox.showinfo("OK", "Auto agregado")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def guardar_moto(self):
        try:
            if self.cilindrada.get().strip() == "":
                messagebox.showerror("Error", "Ingresa cilindrada")
                return

            self.controlador.agregar_moto(
                self.serie.get(),
                self.marca.get(),
                self.modelo.get(),
                self.anio.get(),
                self.precio.get(),
                self.cilindrada.get()
            )

            self.limpiar_campos()
            messagebox.showinfo("OK", "Moto agregada")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def limpiar_campos(self):
        for campo in [
            self.serie,
            self.marca,
            self.modelo,
            self.anio,
            self.precio,
            self.cilindrada
        ]:
            campo.delete(0, "end")

    # -------------------------
    # INVENTARIO (TABLA PRO)
    # -------------------------
    def inventario(self):
        self.limpiar()
        f = self.contenedor()

        ctk.CTkLabel(
            f,
            text="Inventario",
            font=("Arial", 20, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=20)

        columnas = ("Tipo", "Serie", "Marca", "Modelo", "Precio")

        self.tabla = ttk.Treeview(
            f,
            columns=columnas,
            show="headings",
            height=10
        )

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=120)

        self.tabla.grid(row=1, column=0, columnspan=2, pady=10)

        self.refrescar_tabla()

        self.boton(f, "Eliminar", self.eliminar, 2)
        self.boton(f, "Vender", self.ir_venta, 3)
        self.boton(f, "Volver", self.menu, 4)

    def refrescar_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for v in self.controlador.obtener():
            info = v.obtener_info()

            self.tabla.insert("", "end", values=(
                type(v).__name__,
                info[0],
                info[1],
                info[2],
                info[4]
            ))

    def obtener_serie(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            messagebox.showerror("Error", "Selecciona un vehículo")
            return None

        valores = self.tabla.item(seleccion[0], "values")
        return valores[1]

    def eliminar(self):
        ns = self.obtener_serie()
        if ns:
            self.controlador.eliminar(ns)
            self.refrescar_tabla()

    def ir_venta(self):
        ns = self.obtener_serie()
        if ns:
            self.ns_sel = ns
            self.venta()

    # -------------------------
    # VENTA
    # -------------------------
    def venta(self):
        self.limpiar()
        f = self.contenedor()

        ctk.CTkLabel(
            f,
            text="Registrar Venta",
            font=("Arial", 18, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=20)

        ctk.CTkLabel(f, text="Descuento (%)")\
            .grid(row=1, column=0)

        self.desc = ctk.CTkEntry(f)
        self.desc.grid(row=1, column=1)

        self.boton(f, "Aplicar", self.aplicar, 2)
        self.boton(f, "Volver", self.inventario, 3)

    def aplicar(self):
        texto = self.desc.get().strip()

        if texto == "":
            messagebox.showerror("Error", "Ingresa un descuento")
            return

        try:
            d = float(texto)
        except:
            messagebox.showerror("Error", "Debe ser número")
            return

        if d < 0 or d > 100:
            messagebox.showerror("Error", "Entre 0 y 100")
            return

        precio = self.controlador.vender(self.ns_sel, d)

        if precio is None:
            messagebox.showerror("Error", "No encontrado")
            return

        messagebox.showinfo("Venta", f"Precio final: {precio}")

        self.inventario()