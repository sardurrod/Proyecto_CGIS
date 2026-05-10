import tkinter as tk
from tkinter import messagebox, ttk
from datetime import date

from proyecto.controladores.paciente_controller import PacienteController
from proyecto.controladores.tension_controller import TensionController
from proyecto.views.estilos import (
    COLOR_FONDO,
    COLOR_TARJETA,
    COLOR_PRINCIPAL,
    COLOR_PRINCIPAL_OSCURO,
    COLOR_TEXTO,
    COLOR_TEXTO_SUAVE,
    configurar_ventana,
    crear_boton,
    crear_entry,
    crear_label,
    crear_subtitulo,
    crear_titulo,
)


class AltaTensionView(tk.Toplevel):
    def __init__(self, master=None, on_save=None):
        super().__init__(master)
        configurar_ventana(self, "Nueva Tensión", 590, 650)
        self.resizable(False, False)

        self.tension_controller = TensionController()
        self.paciente_controller = PacienteController()
        self.on_save = on_save
        self.pacientes = self.paciente_controller.listar_altas()

        self.mapa_pacientes = {
            f"{p.nombre} {p.apellido}": p.id
            for p in self.pacientes
        }

        self.paciente_seleccionado = None
        self.placeholder_paciente = "Buscar paciente..."

        crear_titulo(self, "Nueva Tensión").pack(pady=(18, 2))
        crear_subtitulo(self, "Registra una nueva medición para un paciente").pack(pady=(0, 14))

        form = tk.Frame(self, bg=COLOR_FONDO)
        form.pack(pady=5)

        self.crear_buscador_paciente(form, "Paciente:", 0)

        self.sistolica_entry = self.crear_campo(form, "Sistólica:", 3)
        self.diastolica_entry = self.crear_campo(form, "Diastólica:", 4)

        metodos, sitios, brazaletes, dispositivos = self.cargar_opciones_tensiones()

        self.metodo_var = self.crear_selector(form, "Método:", 5, metodos)
        self.sitio_var = self.crear_selector(form, "Sitio:", 6, sitios)
        self.brazalete_var = self.crear_selector(form, "Brazalete:", 7, brazaletes)
        self.dispositivo_var = self.crear_selector(form, "Dispositivo:", 8, dispositivos)

        estados = self.cargar_opciones_estados()
        self.estado_var = self.crear_selector(form, "Estado:", 9, estados)

        self.dia_var, self.mes_var, self.anio_var = self.crear_selector_fecha(
            form,
            "Fecha:",
            10
        )

        botones = tk.Frame(self, bg=COLOR_FONDO)
        botones.pack(pady=18)

        crear_boton(botones, "Guardar", self.guardar, ancho=13).grid(row=0, column=0, padx=7)
        crear_boton(botones, "Cancelar", self.destroy, ancho=13, tipo="secundario").grid(row=0, column=1, padx=7)

    def crear_buscador_paciente(self, frame, texto, fila):
        crear_label(frame, texto).grid(row=fila, column=0, sticky="e", padx=8, pady=7)

        buscador_frame = tk.Frame(frame, bg=COLOR_FONDO)
        buscador_frame.grid(row=fila, column=1, sticky="w", padx=8, pady=7)

        self.paciente_var = tk.StringVar()

        self.paciente_entry = tk.Entry(
            buscador_frame,
            textvariable=self.paciente_var,
            width=34,
            font=("Segoe UI", 10),
            bg="white",
            fg=COLOR_TEXTO_SUAVE,
            relief="solid",
            bd=1,
            highlightthickness=1,
            highlightbackground="#B6DDF2",
            highlightcolor=COLOR_PRINCIPAL,
        )
        self.paciente_entry.grid(row=0, column=0, sticky="w")

        self.paciente_entry.insert(0, self.placeholder_paciente)
        self.paciente_entry.bind("<FocusIn>", self.limpiar_placeholder_paciente)
        self.paciente_entry.bind("<FocusOut>", self.restaurar_placeholder_paciente)

        self.paciente_var.trace_add("write", self.filtrar_pacientes)

        self.lista_pacientes = tk.Listbox(
            frame,
            width=38,
            height=3,
            font=("Segoe UI", 10),
            bg=COLOR_TARJETA,
            fg=COLOR_TEXTO,
            selectbackground=COLOR_PRINCIPAL,
            selectforeground="white",
            relief="solid",
            bd=1,
            highlightthickness=1,
            highlightbackground="#B6DDF2",
            highlightcolor=COLOR_PRINCIPAL
        )
        self.lista_pacientes.grid(row=fila + 1, column=1, sticky="w", padx=8, pady=(0, 4))
        self.lista_pacientes.bind("<<ListboxSelect>>", self.seleccionar_paciente)
        self.lista_pacientes.grid_remove()

        self.paciente_seleccionado_label = tk.Label(
            frame,
            text="",
            font=("Segoe UI", 9, "italic"),
            bg=COLOR_FONDO,
            fg=COLOR_TEXTO_SUAVE,
        )
        self.paciente_seleccionado_label.grid(row=fila + 2, column=1, sticky="w", padx=8, pady=(0, 8))

    def limpiar_placeholder_paciente(self, event=None):
        if self.paciente_var.get() == self.placeholder_paciente:
            self.paciente_entry.delete(0, tk.END)
            self.paciente_entry.config(fg=COLOR_TEXTO)

    def restaurar_placeholder_paciente(self, event=None):
        if self.paciente_var.get().strip() == "":
            self.paciente_entry.insert(0, self.placeholder_paciente)
            self.paciente_entry.config(fg=COLOR_TEXTO_SUAVE)
            self.mostrar_lista_pacientes([])

    def mostrar_lista_pacientes(self, pacientes):
        self.lista_pacientes.delete(0, tk.END)

        if not pacientes:
            self.lista_pacientes.grid_remove()
            return

        for paciente in pacientes:
            self.lista_pacientes.insert(tk.END, paciente)

        self.lista_pacientes.grid()

    def filtrar_pacientes(self, *args):
        texto = self.paciente_var.get().lower().strip()

        if texto == self.placeholder_paciente.lower():
            self.mostrar_lista_pacientes([])
            return

        if self.paciente_seleccionado != self.paciente_var.get():
            self.paciente_seleccionado = None
            self.paciente_seleccionado_label.config(
                text="Paciente seleccionado: ninguno",
                fg=COLOR_TEXTO_SUAVE
            )

        if texto == "":
            self.mostrar_lista_pacientes([])
            return

        pacientes_filtrados = [
            nombre
            for nombre in self.mapa_pacientes.keys()
            if texto in nombre.lower()
        ]

        self.mostrar_lista_pacientes(pacientes_filtrados[:5])

    def seleccionar_paciente(self, event=None):
        seleccion = self.lista_pacientes.curselection()

        if not seleccion:
            return

        nombre_paciente = self.lista_pacientes.get(seleccion[0])

        self.paciente_seleccionado = nombre_paciente
        self.paciente_var.set(nombre_paciente)
        self.paciente_entry.config(fg=COLOR_TEXTO)
        self.paciente_seleccionado_label.config(
            text=f"Paciente seleccionado: {nombre_paciente}",
            fg=COLOR_PRINCIPAL_OSCURO
        )
        self.mostrar_lista_pacientes([])

    def crear_campo(self, frame, texto, fila):
        crear_label(frame, texto).grid(row=fila, column=0, sticky="e", padx=8, pady=7)

        entry = crear_entry(frame, ancho=30)
        entry.grid(row=fila, column=1, sticky="w", padx=8, pady=7)

        return entry

    def crear_selector(self, frame, texto, fila, opciones):
        crear_label(frame, texto).grid(row=fila, column=0, sticky="e", padx=8, pady=7)

        variable = tk.StringVar()
        variable.set("Seleccionar")

        selector = ttk.Combobox(
            frame,
            textvariable=variable,
            values=opciones,
            state="readonly",
            width=32,
            font=("Segoe UI", 10)
        )

        selector.grid(row=fila, column=1, sticky="w", padx=8, pady=7)

        return variable

    def crear_selector_fecha(self, frame, texto, fila):
        crear_label(frame, texto).grid(row=fila, column=0, sticky="e", padx=8, pady=7)

        fecha_frame = tk.Frame(frame, bg=COLOR_FONDO)
        fecha_frame.grid(row=fila, column=1, sticky="w", padx=8, pady=7)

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

    def obtener_fecha_tension(self):
        dia = self.dia_var.get()
        mes = self.mes_var.get()
        anio = self.anio_var.get()

        if dia == "Día" or mes == "Mes" or anio == "Año":
            messagebox.showwarning("Aviso", "Selecciona la fecha completa.")
            return None

        return f"{anio}-{mes}-{dia}"

    def cargar_opciones_tensiones(self):
        tensiones = self.tension_controller.listar()

        metodos = sorted(set(t.metodo for t in tensiones if t.metodo))
        sitios = sorted(set(t.sitio for t in tensiones if t.sitio))
        brazaletes = sorted(set(t.brazalete for t in tensiones if t.brazalete))
        dispositivos = sorted(set(t.dispositivo for t in tensiones if t.dispositivo))

        if not metodos:
            metodos = [
                "Oscillometry",
                "Auscultation - manual",
                "Auscultation - automatic",
            ]

        if not sitios:
            sitios = [
                "Wrist Right",
                "Wrist Left",
                "Ankle Left",
                "Thigh Right",
            ]

        if not brazaletes:
            brazaletes = [
                "Adult standard",
                "Adult large",
                "Thigh extra large",
            ]

        if not dispositivos:
            dispositivos = [
                "Home oscillometric device",
                "Ambulatory oscillometric device",
            ]

        return metodos, sitios, brazaletes, dispositivos

    def cargar_opciones_estados(self):
        tensiones = self.tension_controller.listar()

        estados = sorted(set(t.estado for t in tensiones if t.estado))

        if not estados:
            estados = [
                "final",
                "corregido",
            ]

        return estados

    def validar_selectores(self):
        if not self.paciente_seleccionado:
            messagebox.showwarning("Aviso", "Busca un paciente y selecciónalo de la lista.")
            return False

        if self.metodo_var.get() == "Seleccionar":
            messagebox.showwarning("Aviso", "Selecciona un método.")
            return False

        if self.sitio_var.get() == "Seleccionar":
            messagebox.showwarning("Aviso", "Selecciona un sitio.")
            return False

        if self.brazalete_var.get() == "Seleccionar":
            messagebox.showwarning("Aviso", "Selecciona un brazalete.")
            return False

        if self.dispositivo_var.get() == "Seleccionar":
            messagebox.showwarning("Aviso", "Selecciona un dispositivo.")
            return False

        if self.estado_var.get() == "Seleccionar":
            messagebox.showwarning("Aviso", "Selecciona un estado.")
            return False

        return True

    def validar_tension(self):
        try:
            sistolica = int(self.sistolica_entry.get())
            diastolica = int(self.diastolica_entry.get())
        except ValueError:
            messagebox.showerror(
                "Error",
                "La sistólica y la diastólica deben ser números válidos."
            )
            return None

        if sistolica <= 0 or diastolica <= 0:
            messagebox.showerror(
                "Error",
                "La sistólica y la diastólica deben ser mayores que 0."
            )
            return None

        return sistolica, diastolica

    def calcular_valoracion(self, sistolica, diastolica):
        if sistolica < 90 or diastolica < 60:
            return "Hipotensión"

        if sistolica < 120 and diastolica < 80:
            return "Normal"

        if sistolica < 130 and diastolica < 80:
            return "Elevada"

        if sistolica < 140 or diastolica < 90:
            return "Hipertensión Etapa 1"

        return "Hipertensión Etapa 2"

    def guardar(self):
        if not self.validar_selectores():
            return

        tension_validada = self.validar_tension()

        if tension_validada is None:
            return

        fecha_tension = self.obtener_fecha_tension()

        if fecha_tension is None:
            return

        sistolica, diastolica = tension_validada
        valoracion = self.calcular_valoracion(sistolica, diastolica)

        id_paciente = self.mapa_pacientes.get(self.paciente_seleccionado)

        if not id_paciente:
            messagebox.showwarning("Aviso", "Selecciona un paciente válido.")
            return

        try:
            self.tension_controller.crear(
                id_paciente,
                str(sistolica),
                str(diastolica),
                self.metodo_var.get(),
                self.sitio_var.get(),
                self.brazalete_var.get(),
                self.dispositivo_var.get(),
                self.estado_var.get(),
                fecha_tension,
                valoracion,
            )

            messagebox.showinfo(
                "Correcto",
                f"Tensión creada correctamente.\nValoración automática: {valoracion}"
            )

            if self.on_save:
                self.on_save()

            self.destroy()

        except Exception as error:
            messagebox.showerror("Error", str(error))