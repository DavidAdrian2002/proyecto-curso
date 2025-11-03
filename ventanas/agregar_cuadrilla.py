# ventanas/agregar_cuadrilla.py

import tkinter as tk
from tkinter import ttk, messagebox
from clases.cuadrilla import Cuadrilla
from db import Database

def ventana_agregar_cuadrilla(root):
    ventana = tk.Toplevel(root)
    ventana.title("Agregar Cuadrilla")
    ventana.geometry("350x150")
    ventana.resizable(False, False)
    ventana.transient(root)

    db = Database()
    cuadrilla_obj = Cuadrilla(db)

    # --- Frame principal ---
    frame = ttk.Frame(ventana, padding=20)
    frame.pack(expand=True, fill="both")

    # Nombre de la cuadrilla
    ttk.Label(frame, text="Nombre de la cuadrilla:").grid(row=0, column=0, sticky="e", pady=10)
    entry_nombre = ttk.Entry(frame, width=25)
    entry_nombre.grid(row=0, column=1, pady=10)

    # --- Función para guardar ---
    def guardar_cuadrilla():
        nombre = entry_nombre.get().strip()

        if not nombre:
            messagebox.showwarning("Error", "Debe ingresar un nombre para la cuadrilla.")
            return

        cuadrilla_id = cuadrilla_obj.crear(nombre)
        if cuadrilla_id:
            messagebox.showinfo("Éxito", f"Cuadrilla '{nombre}' agregada correctamente.")
            ventana.destroy()
        else:
            messagebox.showerror("Error", "No se pudo agregar la cuadrilla.")

    # --- Botones ---
    ttk.Button(frame, text="Guardar", command=guardar_cuadrilla).grid(row=1, column=0, columnspan=2, pady=15)
    ttk.Button(frame, text="Cancelar", command=ventana.destroy).grid(row=2, column=0, columnspan=2, pady=5)

    ventana.bind("<Escape>", lambda e: ventana.destroy())
