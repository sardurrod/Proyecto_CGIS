import tkinter as tk
from tkinter import messagebox, ttk

from proyecto.controladores.paciente_controller import PacienteController
from proyecto.controladores.tension_controller import TensionController
from proyecto.views.alta_tension_view import AltaTensionView
from proyecto.views.estilos import (
    COLOR_FONDO,
    configurar_ventana,
    configurar_tabla,
    crear_boton,
    crear_label,
    crear_subtitulo,
    crear_titulo,
)


class TensionView(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        configurar_ventana(self, "Gestión de Tensiones", 1080, 600)

        self.tension_controller = TensionController()
        self.paciente_controller = PacienteController()

        self.tensiones = []
        self.tensiones_mostradas = []
        self.pacientes = []
        self.mapa_pacientes = {}

        crear_titulo(self, "Tensiones").pack(pady=(18, 2))
        crear_subtitulo(self, "Historial de mediciones por paciente").pack(pady=(0, 12))

        filtro_frame = tk.Frame(self, bg=COLOR_FONDO)
        filtro_frame.pack(pady=(5, 10))

        crear_label(filtro_frame, "Filtrar por paciente:").grid(row=0, column=0, padx=8)

        self.filtro_paciente_var = tk.StringVar(value="Todos")
        self.pacientes = self.paciente_controller.listar()

        self.mapa_pacientes = {
            f"{p.nombre} {p.apellido}": p.id
            for p in self.pacientes
        }

        opciones_pacientes = ["Todos"] + list(self.mapa_pacientes.keys())

        self.filtro_paciente_combo = ttk.Combobox(
            filtro_frame,
            textvariable=self.filtro_paciente_var,
            values=opciones_pacientes,
            state="readonly",
            width=38,
            font=("Segoe UI", 10)
        )
        self.filtro_paciente_combo.grid(row=0, column=1, padx=8)
        self.filtro_paciente_combo.bind("<<ComboboxSelected>>", self.filtrar_tensiones)

        configurar_tabla()

        contenedor = tk.Frame(self, bg=COLOR_FONDO)
        contenedor.pack(fill="both", expand=True, padx=18, pady=8)

        columnas = ("paciente", "sistolica", "diastolica", "fecha", "valoracion", "estado", "rango")
        self.tabla = ttk.Treeview(contenedor, columns=columnas, show="headings", height=15)

        self.tabla.heading("paciente", text="Paciente")
        self.tabla.heading("sistolica", text="Sistólica")
        self.tabla.heading("diastolica", text="Diastólica")
        self.tabla.heading("fecha", text="Fecha")
        self.tabla.heading("valoracion", text="Valoración")
        self.tabla.heading("estado", text="Estado")
        self.tabla.heading("rango", text="Rango")

        self.tabla.column("paciente", width=220)
        self.tabla.column("sistolica", width=80, anchor="center")
        self.tabla.column("diastolica", width=80, anchor="center")
        self.tabla.column("fecha", width=130, anchor="center")
        self.tabla.column("valoracion", width=280)
        self.tabla.column("estado", width=90, anchor="center")
        self.tabla.column("rango", width=120, anchor="center")

        scrollbar = ttk.Scrollbar(contenedor, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)

        self.tabla.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        botones = tk.Frame(self, bg=COLOR_FONDO)
        botones.pack(pady=14)

        crear_boton(botones, "Nueva", self.abrir_alta, ancho=14).grid(row=0, column=0, padx=5)
        crear_boton(botones, "Eliminar", self.eliminar, ancho=14, tipo="peligro").grid(row=0, column=1, padx=5)
        crear_boton(botones, "Actualizar", self.cargar_tensiones, ancho=14, tipo="secundario").grid(row=0, column=2, padx=5)
        crear_boton(botones, "Cerrar", self.destroy, ancho=14, tipo="secundario").grid(row=0, column=3, padx=5)

        self.cargar_tensiones()

    def cargar_tensiones(self):
        self.tensiones = self.tension_controller.listar()

        if not self.tensiones:
            self.mostrar_tensiones([])
            messagebox.showinfo(
                "Sin tensiones",
                "No hay tensiones en MongoDB.\n\n"
                "Comprueba que existe la colección 'tensiones' en la base de datos 'db_pymongo'."
            )
            return

        self.actualizar_filtro_pacientes()
        self.filtrar_tensiones()

    def mostrar_tensiones(self, tensiones):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        self.tensiones_mostradas = tensiones

        for indice, tension in enumerate(self.tensiones_mostradas):
            paciente = self.obtener_nombre_paciente(tension.id_paciente)
            rango = "En rango" if tension.valor_en_rango else "Fuera de rango"

            self.tabla.insert(
                "",
                tk.END,
                iid=str(indice),
                values=(
                    paciente,
                    tension.sistolica,
                    tension.diastolica,
                    tension.fecha,
                    tension.valoracion,
                    tension.estado,
                    rango,
                ),
            )

    def actualizar_filtro_pacientes(self):
        seleccion_actual = self.filtro_paciente_var.get()

        self.pacientes = self.paciente_controller.listar()

        self.mapa_pacientes = {
            f"{p.nombre} {p.apellido}": p.id
            for p in self.pacientes
        }

        opciones_pacientes = ["Todos"] + list(self.mapa_pacientes.keys())

        self.filtro_paciente_combo["values"] = opciones_pacientes

        if seleccion_actual in opciones_pacientes:
            self.filtro_paciente_var.set(seleccion_actual)
        else:
            self.filtro_paciente_var.set("Todos")

    def filtrar_tensiones(self, event=None):
        filtro = self.filtro_paciente_var.get()

        if filtro == "Todos":
            self.mostrar_tensiones(self.tensiones)
            return

        id_paciente = self.mapa_pacientes.get(filtro)

        tensiones_filtradas = [
            tension
            for tension in self.tensiones
            if tension.id_paciente == id_paciente
        ]

        self.mostrar_tensiones(tensiones_filtradas)

    def obtener_nombre_paciente(self, id_paciente):
        for paciente in self.pacientes:
            if paciente.id == id_paciente:
                return f"{paciente.nombre} {paciente.apellido}"

        return "Paciente no encontrado"

    def abrir_alta(self):
        AltaTensionView(self, on_save=self.cargar_tensiones)

    def obtener_tension_seleccionada(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona una tensión.")
            return None

        indice = int(seleccion[0])
        return self.tensiones_mostradas[indice]

    def eliminar(self):
        tension = self.obtener_tension_seleccionada()

        if tension and messagebox.askyesno("Confirmar", "¿Eliminar esta tensión?"):
            self.tension_controller.eliminar(tension.id)
            self.cargar_tensiones()