import tkinter as tk
from tkinter import messagebox
from proyecto.views.estadisticas_view import EstadisticasView
from pymongo.errors import ServerSelectionTimeoutError

from proyecto.views.paciente_view import PacienteView
from proyecto.views.tension_view import TensionView
from proyecto.dependencias.conexion_db import get_db
from proyecto.views.estilos import (
    COLOR_FONDO,
    COLOR_PRINCIPAL_OSCURO,
    COLOR_TEXTO_SUAVE,
    configurar_ventana,
    crear_boton,
)


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        configurar_ventana(self, "Panel Principal", 730, 700)
        self.resizable(False, False)

        tk.Label(
            self,
            text="Bienvenido",
            font=("Segoe UI", 26, "bold"),
            bg=COLOR_FONDO,
            fg=COLOR_PRINCIPAL_OSCURO,
        ).pack(pady=(28, 4))

        tk.Label(
            self,
            text="Gestión de pacientes y tensiones",
            font=("Segoe UI", 18),
            bg=COLOR_FONDO,
            fg=COLOR_TEXTO_SUAVE,
        ).pack(pady=(0, 22))

        panel = tk.Frame(self, bg=COLOR_FONDO)
        panel.pack()

        crear_boton(panel, "Pacientes", self.abrir_pacientes, ancho=24).pack(pady=7)
        crear_boton(panel, "Tensiones", self.abrir_tensiones, ancho=24).pack(pady=7)
        crear_boton(panel, "Estadísticas", self.abrir_estadisticas, ancho=24).pack(pady=7)
        crear_boton(panel, "Salir", self.destroy, ancho=24, tipo="secundario").pack(pady=(18, 7))

        self.comprobar_mongodb()

    def comprobar_mongodb(self):
        try:
            get_db().client.admin.command("ping")
        except ServerSelectionTimeoutError:
            messagebox.showerror(
                "Error de MongoDB",
                "No se puede conectar con MongoDB.\n\n"
                "Abre MongoDB Compass y comprueba que la conexión LOCAL está activa."
            )


    def abrir_pacientes(self):
        PacienteView(self)

    def abrir_tensiones(self):
        TensionView(self)
    
    def abrir_estadisticas(self):
        EstadisticasView(self)
