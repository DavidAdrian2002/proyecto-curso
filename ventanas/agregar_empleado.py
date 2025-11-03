import tkinter as tk
from tkinter import ttk, messagebox
from clases.empleado import Empleado
from db import Database
import re

def centrar_ventana(ventana, ancho, alto):
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    x = (pantalla_ancho - ancho) // 2
    y = (pantalla_alto - alto) // 2
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

def ventana_agregar_empleado(root):
    ventana = tk.Toplevel(root)
    ventana.title("Agregar Empleado")
    ventana.resizable(False, False)

    ancho, alto = 520, 450  # Bajé un poco el alto por menos campos
    centrar_ventana(ventana, ancho, alto)

    # --- Frame principal ---
    frame = ttk.Frame(ventana, padding=20)
    frame.pack(expand=True, fill="both")

    # --- Estilo elegante ---
    style = ttk.Style()
    style.configure("TLabel", font=("Segoe UI", 11))
    style.configure("TEntry", padding=5)
    style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=6)

    # --- Campos (quitados puesto, cuadrilla y cobertura) ---
    labels = [
        "Nombre completo:",
        "DNI:",
        "Número de teléfono:",
        "Provincia:",
        "Localidad:",
        "Dirección:",
        "Nacionalidad:",
    ]

    entries = {}

    for i, label in enumerate(labels):
        ttk.Label(frame, text=label).grid(row=i, column=0, sticky="w", pady=6)
        entry = ttk.Entry(frame, width=35)
        entry.grid(row=i, column=1, pady=6)
        entries[label] = entry

    # Función para formatear el DNI mientras se escribe
    def formatear_dni(event=None):
        texto = entries["DNI:"].get()
        # Quitamos todo lo que no sea número
        solo_numeros = re.sub(r'\D', '', texto)
        # Cortamos a máximo 8 dígitos
        solo_numeros = solo_numeros[:8]
        # Formateamos como 00.111.222
        partes = []
        if len(solo_numeros) > 2:
            partes.append(solo_numeros[:2])
            if len(solo_numeros) > 5:
                partes.append(solo_numeros[2:5])
                partes.append(solo_numeros[5:])
            else:
                partes.append(solo_numeros[2:])
        else:
            partes.append(solo_numeros)
        texto_formateado = '.'.join(partes)
        # Para evitar que el cursor salte, solo actualizamos si cambió
        if texto != texto_formateado:
            entries["DNI:"].delete(0, tk.END)
            entries["DNI:"].insert(0, texto_formateado)

    # Asociamos el evento key release para formatear el DNI
    entries["DNI:"].bind("<KeyRelease>", formatear_dni)

    # Checkbox para es_jefe
    es_jefe_var = tk.BooleanVar()
    chk_jefe = ttk.Checkbutton(frame, text="Es Jefe", variable=es_jefe_var)
    chk_jefe.grid(row=len(labels), column=1, sticky="w", pady=8)

    # --- Función guardar ---
    def guardar_empleado():
        nombre = entries["Nombre completo:"].get().strip()
        dni = entries["DNI:"].get().strip()
        telefono = entries["Número de teléfono:"].get().strip()
        provincia = entries["Provincia:"].get().strip()
        localidad = entries["Localidad:"].get().strip()
        direccion = entries["Dirección:"].get().strip()
        nacionalidad = entries["Nacionalidad:"].get().strip()
        es_jefe = es_jefe_var.get()

        # Validar que todos los campos estén completos
        campos = [nombre, dni, telefono, provincia, localidad, direccion, nacionalidad]
        if any(not campo for campo in campos):
            messagebox.showwarning("Campos incompletos", "Por favor completa todos los campos antes de guardar.")
            return

        db = Database()
        empleado = Empleado(db)

        nuevo_id = empleado.crear(
            nombre=nombre,
            dni=dni,
            puesto_id=None,
            cuadrilla_id=None,
            es_jefe=es_jefe,
            cobertura_id=None,
            telefono=telefono,
            provincia=provincia,
            localidad=localidad,
            direccion=direccion,
            nacionalidad=nacionalidad
        )

        if nuevo_id:
            messagebox.showinfo("Éxito", f"Empleado agregado con ID: {nuevo_id}")
        else:
            messagebox.showerror("Error", "No se pudo agregar el empleado.")

    # --- Botones ---
    ttk.Button(frame, text="Guardar", command=guardar_empleado).grid(row=len(labels)+1, column=0, pady=20)
    ttk.Button(frame, text="Cancelar", command=ventana.destroy).grid(row=len(labels)+1, column=1, pady=20, sticky="e")

    # Ajustar columnas
    frame.columnconfigure(0, weight=1)
    frame.columnconfigure(1, weight=2)
