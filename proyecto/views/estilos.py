import tkinter as tk
from tkinter import ttk


COLOR_FONDO = "#EAF4FF"
COLOR_TARJETA = "#FFFFFF"
COLOR_PRINCIPAL = "#0F6C81"
COLOR_PRINCIPAL_OSCURO = "#084C61"
COLOR_PRINCIPAL_CLARO = "#D8F3FF"
COLOR_SECUNDARIO = "#38A3C7"
COLOR_TEXTO = "#102A43"
COLOR_TEXTO_SUAVE = "#486581"
COLOR_BORDE = "#B6DDF2"
COLOR_PELIGRO = "#D64545"
COLOR_PELIGRO_OSCURO = "#A61B1B"

FUENTE_TITULO = ("Segoe UI", 22, "bold")
FUENTE_SUBTITULO = ("Segoe UI", 14, "bold")
FUENTE_NORMAL = ("Segoe UI", 10)
FUENTE_BOTON = ("Segoe UI", 10, "bold")


def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    x = int((pantalla_ancho / 2) - (ancho / 2))
    y = int((pantalla_alto / 2) - (alto / 2))
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")


def configurar_ventana(ventana, titulo, ancho, alto):
    ventana.title(titulo)
    centrar_ventana(ventana, ancho, alto)
    ventana.configure(bg=COLOR_FONDO)


def crear_titulo(master, texto):
    return tk.Label(
        master,
        text=texto,
        font=FUENTE_TITULO,
        bg=COLOR_FONDO,
        fg=COLOR_PRINCIPAL_OSCURO,
    )


def crear_subtitulo(master, texto):
    return tk.Label(
        master,
        text=texto,
        font=FUENTE_NORMAL,
        bg=COLOR_FONDO,
        fg=COLOR_TEXTO_SUAVE,
    )


def crear_boton(master, texto, comando, ancho=16, tipo="principal"):
    if tipo == "peligro":
        fondo = COLOR_PELIGRO
        activo = COLOR_PELIGRO_OSCURO
    elif tipo == "secundario":
        fondo = COLOR_SECUNDARIO
        activo = COLOR_PRINCIPAL
    else:
        fondo = COLOR_PRINCIPAL
        activo = COLOR_PRINCIPAL_OSCURO

    return tk.Button(
        master,
        text=texto,
        width=ancho,
        command=comando,
        bg=fondo,
        fg="white",
        activebackground=activo,
        activeforeground="white",
        font=FUENTE_BOTON,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=8,
        pady=6,
    )


def crear_label(master, texto):
    return tk.Label(
        master,
        text=texto,
        font=FUENTE_NORMAL,
        bg=COLOR_FONDO,
        fg=COLOR_TEXTO,
    )


def crear_entry(master, ancho=28):
    return tk.Entry(
        master,
        width=ancho,
        font=FUENTE_NORMAL,
        bg="white",
        fg=COLOR_TEXTO,
        relief="solid",
        bd=1,
        highlightthickness=1,
        highlightbackground=COLOR_BORDE,
        highlightcolor=COLOR_SECUNDARIO,
    )


def configurar_tabla():
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Treeview",
        background="white",
        foreground=COLOR_TEXTO,
        rowheight=30,
        fieldbackground="white",
        font=FUENTE_NORMAL,
        bordercolor=COLOR_BORDE,
        borderwidth=1,
    )

    style.configure(
        "Treeview.Heading",
        background=COLOR_PRINCIPAL,
        foreground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
    )

    style.map(
        "Treeview",
        background=[("selected", COLOR_SECUNDARIO)],
        foreground=[("selected", "white")],
    )
