import tkinter as tk
from PIL import Image, ImageTk, ImageDraw, ImageFilter
from clases.cuadrilla import Cuadrilla
from db import Database
from ventanas.agregar_cuadrilla import ventana_agregar_cuadrilla
from ventanas.ver_cuadrilla import ventana_ver_cuadrillas

def ventana_cuadrilla(root):
    ventana = tk.Toplevel(root)
    ventana.title("Gestión de Cuadrillas")
    ventana.attributes("-fullscreen", True)

    ancho_ventana = ventana.winfo_screenwidth()
    alto_ventana = ventana.winfo_screenheight()

    # --- Crear imagen de fondo difuminada con degradado azul ---
    imagen_fondo = Image.new("RGB", (ancho_ventana, alto_ventana), "#a3c4f3")  # azul claro inicial
    draw = ImageDraw.Draw(imagen_fondo)
    for i in range(alto_ventana):
        # Degradado vertical: azul claro -> blanco
        color = (
            int(163 + (255-163)*(i/alto_ventana)),  # R
            int(196 + (255-196)*(i/alto_ventana)),  # G
            int(243 + (255-243)*(i/alto_ventana))   # B
        )
        draw.line([(0, i), (ancho_ventana, i)], fill=color)

    imagen_difuminada = imagen_fondo.filter(ImageFilter.GaussianBlur(radius=15))
    fondo_tk = ImageTk.PhotoImage(imagen_difuminada)

    label_fondo = tk.Label(ventana, image=fondo_tk)
    label_fondo.image = fondo_tk
    label_fondo.place(x=0, y=0, relwidth=1, relheight=1)
    label_fondo.lower()

    # --- Título ---
    titulo = tk.Label(
        ventana,
        text="Gestión de Cuadrillas",
        font=("Arial", 30, "bold"),
        bg="#f0f0f0",  # color sólido claro en lugar de semitransparente
        fg="#333"
    )
    titulo.place(relx=0.5, rely=0.15, anchor="center")

    # --- Base de datos y clase ---
    db = Database()
    cuadrilla_obj = Cuadrilla(db)

    # --- Botones ---
    btn_agregar = tk.Button(
        ventana,
        text="Agregar Cuadrilla",
        font=("Arial", 20, "bold"),
        width=25,
        height=2,
        bg="#0A74DA",
        fg="white",
        activebackground="#095AB2",
        activeforeground="white",
        command=lambda: ventana_agregar_cuadrilla(ventana)
    )
    btn_agregar.place(relx=0.5, rely=0.45, anchor="center")

    btn_ver = tk.Button(
        ventana,
        text="Ver Cuadrillas",
        font=("Arial", 20, "bold"),
        width=25,
        height=2,
        bg="#28A745",
        fg="white",
        activebackground="#218838",
        activeforeground="white",
        command=lambda: ventana_ver_cuadrillas(ventana)
    )
    btn_ver.place(relx=0.5, rely=0.6, anchor="center")

    btn_salir = tk.Button(
        ventana,
        text="Salir",
        font=("Arial", 20, "bold"),
        width=25,
        height=2,
        bg="#DC3545",
        fg="white",
        activebackground="#C82333",
        activeforeground="white",
        command=ventana.destroy
    )
    btn_salir.place(relx=0.5, rely=0.75, anchor="center")

    # Cerrar con Escape
    ventana.bind("<Escape>", lambda e: ventana.destroy())
