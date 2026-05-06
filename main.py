import tkinter as tk
from controlador.controlador import Controlador
from vistas.ventana_principal import VentanaPrincipal

if __name__ == "__main__":
    root = tk.Tk()
    controlador = Controlador()
    app = VentanaPrincipal(root, controlador)
    root.mainloop()