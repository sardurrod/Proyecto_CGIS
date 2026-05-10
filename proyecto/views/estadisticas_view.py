import tkinter as tk

from proyecto.controladores.paciente_controller import PacienteController
from proyecto.controladores.tension_controller import TensionController
from proyecto.views.estilos import (
    COLOR_FONDO,
    COLOR_PRINCIPAL_OSCURO,
    COLOR_TARJETA,
    COLOR_TEXTO,
    COLOR_TEXTO_SUAVE,
    configurar_ventana,
    crear_boton,
    crear_subtitulo,
    crear_titulo,
)


class EstadisticasView(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        configurar_ventana(self, "Estadísticas", 620, 630)
        self.resizable(False, False)

        self.paciente_controller = PacienteController()
        self.tension_controller = TensionController()

        crear_titulo(self, "Estadísticas").pack(pady=(22, 2))
        crear_subtitulo(self, "Resumen general de la base de datos").pack(pady=(0, 18))

        self.crear_panel_estadisticas()

        crear_boton(
            self,
            "Cerrar",
            self.destroy,
            ancho=16,
            tipo="secundario"
        ).pack(pady=20)

    def crear_panel_estadisticas(self):
        pacientes = self.paciente_controller.listar()
        tensiones = self.tension_controller.listar()

        total_pacientes = len(pacientes)
        pacientes_alta = len([p for p in pacientes if p.alta])
        pacientes_baja = len([p for p in pacientes if not p.alta])

        total_tensiones = len(tensiones)
        tensiones_normales = len([
            t for t in tensiones
            if "normal" in t.valoracion.lower()
        ])
        tensiones_fuera_rango = len([
            t for t in tensiones
            if not t.valor_en_rango
        ])

        valores = [
            ("Total pacientes", total_pacientes),
            ("Pacientes de alta", pacientes_alta),
            ("Pacientes de baja", pacientes_baja),
            ("Total tensiones", total_tensiones),
            ("Tensiones normales", tensiones_normales),
            ("Tensiones fuera de rango", tensiones_fuera_rango),
        ]

        panel = tk.Frame(
            self,
            bg=COLOR_TARJETA,
            padx=25,
            pady=20,
            highlightbackground="#B6DDF2",
            highlightthickness=1
        )
        panel.pack(padx=30, pady=10, fill="x")

        for fila, (titulo, valor) in enumerate(valores):
            tk.Label(
                panel,
                text=titulo,
                font=("Segoe UI", 11, "bold"),
                bg=COLOR_TARJETA,
                fg=COLOR_TEXTO,
                anchor="w"
            ).grid(row=fila, column=0, sticky="w", pady=7)

            tk.Label(
                panel,
                text=str(valor),
                font=("Segoe UI", 12, "bold"),
                bg=COLOR_TARJETA,
                fg=COLOR_PRINCIPAL_OSCURO,
                anchor="e"
            ).grid(row=fila, column=1, sticky="e", padx=(80, 0), pady=7)