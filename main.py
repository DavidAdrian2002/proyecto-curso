import tkinter as tk
from tkinter import messagebox
from ventanas.empleados import ventana_empleados
from ventanas.agregar_empleado import ventana_agregar_empleado
from ventanas.agregar_cuadrilla import ventana_agregar_cuadrilla
from ventanas.cuadrilla import ventana_cuadrilla
from PIL import Image, ImageTk, ImageFilter
import os

def centrar_ventana(ventana, ancho, alto):
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    x = (pantalla_ancho - ancho) // 2
    y = (pantalla_alto - alto) // 2
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

def abrir_menu_principal(presentacion):
    presentacion.withdraw()
    crear_menu_principal(presentacion)

def crear_presentacion():
    ventana = tk.Tk()
    ventana.title("Sistema de Gestión de Empleados")
    ventana.geometry("480x400")
    ventana.resizable(False, False)

    centrar_ventana(ventana, 480, 400)

    label_titulo = tk.Label(ventana, text="Sistema de Gestión de Empleados", font=("Arial", 18, "bold"))
    label_titulo.pack(pady=40)

    btn_acceder = tk.Button(ventana, text="Acceder", font=("Arial", 14), width=15,
                            command=lambda: abrir_menu_principal(ventana))
    btn_acceder.pack(pady=10)

    return ventana

def crear_menu_principal(presentacion):
    ventana = tk.Toplevel(presentacion)
    ventana.title("Menú Principal")
    ventana.attributes("-fullscreen", True)

    # --- Imagen de fondo difuminada ---
    script_dir = os.path.dirname(os.path.abspath(__file__))
    imagen_path = os.path.join(script_dir, "imagenes", "menu_fondo.jpg")

    imagen_original = Image.open(imagen_path)
    imagen_difuminada = imagen_original.filter(ImageFilter.GaussianBlur(radius=20))

    ancho_pantalla = ventana.winfo_screenwidth()
    alto_pantalla = ventana.winfo_screenheight()

    imagen_redimensionada = imagen_difuminada.resize(
        (ancho_pantalla, alto_pantalla),
        Image.Resampling.LANCZOS
    )

    imagen_fondo = ImageTk.PhotoImage(imagen_redimensionada)

    fondo_label = tk.Label(ventana, image=imagen_fondo)
    fondo_label.image = imagen_fondo
    fondo_label.place(x=0, y=0, relwidth=1, relheight=1)

    # --- Menú superior ---
    menu_bar = tk.Menu(ventana)
    ventana.config(menu=menu_bar)

    menu_archivo = tk.Menu(menu_bar, tearoff=0)
    menu_bar.add_cascade(label="Archivo", menu=menu_archivo)
    menu_archivo.add_command(label="Exportar datos", command=exportar_datos)

    menu_agregar = tk.Menu(menu_bar, tearoff=0)
    menu_bar.add_cascade(label="Agregar", menu=menu_agregar)
    menu_agregar.add_command(label="Agregar Empleados", command=lambda: ventana_agregar_empleado(ventana))
    menu_agregar.add_command(label="Agregar Puestos", command=agregar_puestos)
    menu_agregar.add_command(label="Agregar Cuadrilla", command=lambda: ventana_agregar_cuadrilla(ventana))
    menu_agregar.add_command(label="Agregar Zona", command=agregar_zona)

    menu_ver = tk.Menu(menu_bar, tearoff=0)
    menu_bar.add_cascade(label="Ver", menu=menu_ver)
    menu_ver.add_command(label="Reportes", command=ver_reportes)

    menu_ayuda = tk.Menu(menu_bar, tearoff=0)
    menu_bar.add_cascade(label="Ayuda", menu=menu_ayuda)
    menu_ayuda.add_command(label="Manual de usuario", command=abrir_manual)
    menu_ayuda.add_command(label="Acerca de", command=acerca_de)

    # --- Botones directamente sobre fondo, sin título ---
    botones_info = [
        ("Empleados", abrir_empleados),
        ("Cuadrilla", lambda: ventana_cuadrilla(ventana)),  # <-- botón corregido
        ("Puestos", abrir_puestos),
        ("Zonas", abrir_zonas),
        ("Administrativo", abrir_administrativo),
        ("Salir", lambda: cerrar(ventana, presentacion))
    ]

    for i, (texto, comando) in enumerate(botones_info):
        btn = tk.Button(
            ventana,
            text=texto,
            font=("Arial", 18, "bold"),
            width=25,
            height=2,
            command=comando,
            bg="#000000",
            fg="white",
            activebackground="#333333",
            activeforeground="white",
            bd=0,
            highlightthickness=0
        )
        btn.place(relx=0.5, rely=0.3 + i * 0.12, anchor="center")

# --- Funciones del menú y botones ---
def agregar_empleados():
    messagebox.showinfo("Agregar", "Aquí se agregará un nuevo empleado.")

def agregar_puestos():
    messagebox.showinfo("Agregar", "Aquí se agregará un nuevo puesto.")

def agregar_cuadrilla():
    ventana_cuadrilla(app)

def agregar_zona():
    messagebox.showinfo("Agregar", "Aquí se agregará una nueva zona.")

def abrir_empleados():
    ventana_empleados(app)

def abrir_cuadrilla():
    ventana_cuadrilla(app)  # <-- función corregida

def abrir_puestos():
    messagebox.showinfo("Puestos", "Aquí se abrirá la gestión de puestos.")

def abrir_zonas():
    messagebox.showinfo("Zonas", "Aquí se abrirá la gestión de zonas.")

def abrir_administrativo():
    messagebox.showinfo("Administrativo", "Aquí se abrirá la sección administrativa.")

def cerrar(ventana_actual, presentacion):
    if messagebox.askyesno("Confirmar salida", "¿Estás seguro que querés salir del sistema?"):
        ventana_actual.destroy()
        presentacion.destroy()

def exportar_datos():
    messagebox.showinfo("Exportar datos", "Función para exportar datos (CSV, Excel, etc).")

def ver_reportes():
    messagebox.showinfo("Reportes", "Aquí se mostrarán reportes y gráficos.")

def abrir_manual():
    messagebox.showinfo("Manual de usuario", "Aquí se mostraría el manual de usuario.")

def acerca_de():
    messagebox.showinfo("Acerca de", "Sistema de Gestión de Empleados v1.0\nDesarrollado por TuNombre")

# --- Ejecutar ---
if __name__ == "__main__":
    app = crear_presentacion()
    app.mainloop()
