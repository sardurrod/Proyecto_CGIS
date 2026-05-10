import tkinter as tk
from tkinter import messagebox, ttk
from datetime import date

from proyecto.controladores.paciente_controller import PacienteController
from proyecto.views.estilos import (
    COLOR_FONDO,
    configurar_ventana,
    crear_boton,
    crear_entry,
    crear_label,
    crear_subtitulo,
    crear_titulo,
)


class AltaPacienteView(tk.Toplevel):
    def __init__(self, master=None, on_save=None):
        super().__init__(master)
        configurar_ventana(self, "Nuevo Paciente", 500, 430)
        self.resizable(False, False)

        self.controller = PacienteController()
        self.on_save = on_save

        crear_titulo(self, "Nuevo Paciente").pack(pady=(20, 2))
        crear_subtitulo(self, "Introduce los datos del paciente").pack(pady=(0, 16))

        form = tk.Frame(self, bg=COLOR_FONDO)
        form.pack(pady=5)

        self.nombre_entry = self.crear_campo(form, "Nombre:", 0)
        self.apellido_entry = self.crear_campo(form, "Apellido:", 1)

        self.dia_var, self.mes_var, self.anio_var = self.crear_selector_fecha(
            form,
            "Fecha nacimiento:",
            2
        )

        self.genero_var = self.crear_selector(
            form,
            "Género:",
            3,
            ["femenino", "masculino", "otro"]
        )

        botones = tk.Frame(self, bg=COLOR_FONDO)
        botones.pack(pady=22)

        crear_boton(botones, "Guardar", self.guardar, ancho=13).grid(row=0, column=0, padx=7)
        crear_boton(botones, "Cancelar", self.destroy, ancho=13, tipo="secundario").grid(row=0, column=1, padx=7)

    def crear_campo(self, frame, texto, fila):
        crear_label(frame, texto).grid(row=fila, column=0, sticky="e", padx=8, pady=8)

        entry = crear_entry(frame, ancho=26)
        entry.grid(row=fila, column=1, padx=8, pady=8, sticky="w")

        return entry

    def crear_selector(self, frame, texto, fila, opciones):
        crear_label(frame, texto).grid(row=fila, column=0, sticky="e", padx=8, pady=8)

        variable = tk.StringVar()
        variable.set("Seleccionar")

        selector = ttk.Combobox(
            frame,
            textvariable=variable,
            values=opciones,
            state="readonly",
            width=24,
            font=("Segoe UI", 10)
        )
        selector.grid(row=fila, column=1, sticky="w", padx=8, pady=8)

        return variable

    def crear_selector_fecha(self, frame, texto, fila):
        crear_label(frame, texto).grid(row=fila, column=0, sticky="e", padx=8, pady=8)

        fecha_frame = tk.Frame(frame, bg=COLOR_FONDO)
        fecha_frame.grid(row=fila, column=1, sticky="w", padx=8, pady=8)

        dia_var = tk.StringVar(value="Día")
        mes_var = tk.StringVar(value="Mes")
        anio_var = tk.StringVar(value="Año")

        dias = [str(i).zfill(2) for i in range(1, 32)]
        meses = [str(i).zfill(2) for i in range(1, 13)]
        anios = [str(i) for i in range(date.today().year, 1900, -1)]

        dia_combo = ttk.Combobox(
            fecha_frame,
            textvariable=dia_var,
            values=dias,
            state="readonly",
            width=5,
            font=("Segoe UI", 10)
        )
        dia_combo.grid(row=0, column=0, padx=(0, 6))

        mes_combo = ttk.Combobox(
            fecha_frame,
            textvariable=mes_var,
            values=meses,
            state="readonly",
            width=5,
            font=("Segoe UI", 10)
        )
        mes_combo.grid(row=0, column=1, padx=(0, 6))

        anio_combo = ttk.Combobox(
            fecha_frame,
            textvariable=anio_var,
            values=anios,
            state="readonly",
            width=8,
            font=("Segoe UI", 10)
        )
        anio_combo.grid(row=0, column=2)

        return dia_var, mes_var, anio_var

    def obtener_fecha_nacimiento(self):
        dia = self.dia_var.get()
        mes = self.mes_var.get()
        anio = self.anio_var.get()

        if dia == "Día" or mes == "Mes" or anio == "Año":
            messagebox.showwarning("Aviso", "Selecciona la fecha de nacimiento completa.")
            return None

        return f"{anio}-{mes}-{dia}"

    def guardar(self):
        if self.genero_var.get() == "Seleccionar":
            messagebox.showwarning("Aviso", "Selecciona un género.")
            return

        fecha_nacimiento = self.obtener_fecha_nacimiento()

        if fecha_nacimiento is None:
            return

        try:
            self.controller.crear(
                self.nombre_entry.get(),
                self.apellido_entry.get(),
                self.genero_var.get(),
                fecha_nacimiento,
            )

            messagebox.showinfo("Correcto", "Paciente creado correctamente.")

            if self.on_save:
                self.on_save()

            self.destroy()

        except Exception as error:
            messagebox.showerror("Error", str(error))