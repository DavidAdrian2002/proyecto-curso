import tkinter as tk
from PIL import Image, ImageTk, ImageFilter
from ventanas.agregar_empleado import ventana_agregar_empleado
from ventanas.ver_empleados import ventana_ver_empleados
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def ventana_empleados(root):
    ventana = tk.Toplevel(root)
    ventana.title("Gestión de Empleados")
    ventana.attributes("-fullscreen", True)

    ancho_ventana = ventana.winfo_screenwidth()
    alto_ventana = ventana.winfo_screenheight()

    ruta_imagen = resource_path("imagenes/menu_empleado.jpg")
    imagen_fondo = Image.open(ruta_imagen)
    imagen_fondo = imagen_fondo.resize((ancho_ventana, alto_ventana), Image.Resampling.LANCZOS)
    imagen_difuminada = imagen_fondo.filter(ImageFilter.GaussianBlur(radius=10))
    fondo_tk = ImageTk.PhotoImage(imagen_difuminada)

    label_fondo = tk.Label(ventana, image=fondo_tk)
    label_fondo.image = fondo_tk
    label_fondo.place(x=0, y=0, relwidth=1, relheight=1)
    label_fondo.lower()  # Envía la imagen de fondo detrás

    # Título
    titulo = tk.Label(
        ventana,
        text="Gestión de Empleados",
        font=("Arial", 30, "bold"),
        bg="#f0f0f0",
        fg="#333"
    )
    titulo.place(relx=0.5, rely=0.15, anchor="center")

    # Botones directamente en la ventana con fondo sólido para visibilidad
    btn_agregar = tk.Button(
        ventana,
        text="Agregar Empleado",
        font=("Arial", 20, "bold"),
        width=25,
        height=2,
        bg="#0A74DA",
        fg="white",
        activebackground="#095AB2",
        activeforeground="white",
        command=lambda: ventana_agregar_empleado(ventana)
    )
    btn_agregar.place(relx=0.5, rely=0.45, anchor="center")

    btn_ver = tk.Button(
        ventana,
        text="Ver Empleados",
        font=("Arial", 20, "bold"),
        width=25,
        height=2,
        bg="#28A745",
        fg="white",
        activebackground="#218838",
        activeforeground="white",
        command=lambda: ventana_ver_empleados(ventana)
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

    ventana.bind("<Escape>", lambda e: ventana.destroy())
