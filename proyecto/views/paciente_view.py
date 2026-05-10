import tkinter as tk
from tkinter import messagebox, ttk

from proyecto.controladores.paciente_controller import PacienteController
from proyecto.views.alta_paciente_view import AltaPacienteView
from proyecto.views.estilos import (
    COLOR_FONDO,
    configurar_ventana,
    configurar_tabla,
    crear_boton,
    crear_entry,
    crear_label,
    crear_subtitulo,
    crear_titulo,
)


class PacienteView(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        configurar_ventana(self, "Gestión de Pacientes", 850, 560)

        self.controller = PacienteController()
        self.pacientes = []
        self.pacientes_mostrados = []

        crear_titulo(self, "Pacientes").pack(pady=(18, 2))
        crear_subtitulo(self, "Listado de pacientes registrados en la base de datos").pack(pady=(0, 12))

        buscador_frame = tk.Frame(self, bg=COLOR_FONDO)
        buscador_frame.pack(pady=(5, 10))

        crear_label(buscador_frame, "Buscar paciente:").grid(row=0, column=0, padx=8)

        self.busqueda_var = tk.StringVar()
        self.busqueda_var.trace_add("write", self.filtrar_pacientes)

        self.busqueda_entry = crear_entry(buscador_frame, ancho=35)
        self.busqueda_entry.config(textvariable=self.busqueda_var)
        self.busqueda_entry.grid(row=0, column=1, padx=8)

        configurar_tabla()

        contenedor = tk.Frame(self, bg=COLOR_FONDO)
        contenedor.pack(fill="both", expand=True, padx=18, pady=8)

        columnas = ("nombre", "genero", "fecha", "estado")
        self.tabla = ttk.Treeview(contenedor, columns=columnas, show="headings", height=13)

        self.tabla.heading("nombre", text="Paciente")
        self.tabla.heading("genero", text="Género")
        self.tabla.heading("fecha", text="Fecha nacimiento")
        self.tabla.heading("estado", text="Estado")

        self.tabla.column("nombre", width=300)
        self.tabla.column("genero", width=130, anchor="center")
        self.tabla.column("fecha", width=170, anchor="center")
        self.tabla.column("estado", width=120, anchor="center")

        scrollbar = ttk.Scrollbar(contenedor, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)

        self.tabla.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        botones = tk.Frame(self, bg=COLOR_FONDO)
        botones.pack(pady=14)

        crear_boton(botones, "Nuevo", self.abrir_alta, ancho=13).grid(row=0, column=0, padx=5)
        crear_boton(botones, "Dar Alta", self.dar_alta, ancho=13).grid(row=0, column=1, padx=5)
        crear_boton(botones, "Dar Baja", self.dar_baja, ancho=13).grid(row=0, column=2, padx=5)
        crear_boton(botones, "Eliminar", self.eliminar, ancho=13, tipo="peligro").grid(row=0, column=3, padx=5)
        crear_boton(botones, "Cerrar", self.destroy, ancho=13, tipo="secundario").grid(row=0, column=4, padx=5)

        self.cargar_pacientes()

    def cargar_pacientes(self):
        self.pacientes = self.controller.listar()
        self.mostrar_pacientes(self.pacientes)

    def mostrar_pacientes(self, pacientes):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        self.pacientes_mostrados = pacientes

        for indice, paciente in enumerate(self.pacientes_mostrados):
            estado = "Alta" if paciente.alta else "Baja"

            self.tabla.insert(
                "",
                tk.END,
                iid=str(indice),
                values=(
                    f"{paciente.nombre} {paciente.apellido}",
                    paciente.genero,
                    paciente.fecha_nacimiento,
                    estado,
                ),
            )

    def filtrar_pacientes(self, *args):
        texto = self.busqueda_var.get().lower().strip()

        if texto == "":
            self.mostrar_pacientes(self.pacientes)
            return

        pacientes_filtrados = []

        for paciente in self.pacientes:
            nombre_completo = f"{paciente.nombre} {paciente.apellido}".lower()
            genero = paciente.genero.lower()
            fecha = paciente.fecha_nacimiento.lower()
            estado = "alta" if paciente.alta else "baja"

            if (
                texto in nombre_completo
                or texto in genero
                or texto in fecha
                or texto in estado
            ):
                pacientes_filtrados.append(paciente)

        self.mostrar_pacientes(pacientes_filtrados)

    def abrir_alta(self):
        AltaPacienteView(self, on_save=self.cargar_pacientes)

    def obtener_paciente_seleccionado(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un paciente.")
            return None

        indice = int(seleccion[0])
        return self.pacientes_mostrados[indice]

    def dar_alta(self):
        paciente = self.obtener_paciente_seleccionado()

        if paciente:
            self.controller.dar_alta(paciente.id)
            self.cargar_pacientes()
            self.busqueda_var.set("")

    def dar_baja(self):
        paciente = self.obtener_paciente_seleccionado()

        if paciente:
            self.controller.dar_baja(paciente.id)
            self.cargar_pacientes()
            self.busqueda_var.set("")

    def eliminar(self):
        paciente = self.obtener_paciente_seleccionado()

        if paciente and messagebox.askyesno("Confirmar", "¿Eliminar este paciente y sus tensiones?"):
            self.controller.eliminar(paciente.id)
            self.cargar_pacientes()
            self.busqueda_var.set("")