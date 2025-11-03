import tkinter as tk
from tkinter import ttk, messagebox
from clases.empleado import Empleado
from db import Database
import re

def ventana_ver_empleados(root):
    ventana = tk.Toplevel(root)
    ventana.title("Ver Empleados")
    ventana.state("zoomed")  # Inicia maximizada

    db = Database()
    empleado_obj = Empleado(db)

    # --- Frame de filtros ---
    filtro_frame = ttk.LabelFrame(ventana, text="Filtros de búsqueda", padding=10)
    filtro_frame.pack(fill="x", padx=10, pady=5)

    tk.Label(filtro_frame, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
    entry_nombre = ttk.Entry(filtro_frame, width=20)
    entry_nombre.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(filtro_frame, text="DNI:").grid(row=0, column=2, padx=5, pady=5)
    entry_dni = ttk.Entry(filtro_frame, width=15)
    entry_dni.grid(row=0, column=3, padx=5, pady=5)

    tk.Label(filtro_frame, text="Provincia:").grid(row=0, column=4, padx=5, pady=5)
    entry_provincia = ttk.Entry(filtro_frame, width=15)
    entry_provincia.grid(row=0, column=5, padx=5, pady=5)

    tk.Label(filtro_frame, text="Nacionalidad:").grid(row=0, column=6, padx=5, pady=5)
    entry_nacionalidad = ttk.Entry(filtro_frame, width=15)
    entry_nacionalidad.grid(row=0, column=7, padx=5, pady=5)

    var_es_jefe = tk.BooleanVar()
    chk_es_jefe = ttk.Checkbutton(filtro_frame, text="Solo jefes", variable=var_es_jefe)
    chk_es_jefe.grid(row=0, column=8, padx=10)

    # --- Función para formatear DNI correctamente ---
    def formatear_dni(entry_widget):
        """Formatea el DNI automáticamente como 11.222.333"""
        texto = re.sub(r'\D', '', entry_widget.get())  # Elimina todo lo que no sea número
        if len(texto) > 8:
            texto = texto[:8]

        # Aplica formato de derecha a izquierda
        partes = []
        while texto:
            partes.insert(0, texto[-3:])
            texto = texto[:-3]
        texto_formateado = ".".join(partes)

        entry_widget.delete(0, tk.END)
        entry_widget.insert(0, texto_formateado)
        entry_widget.icursor(tk.END)

    # Aplicar formato automático al escribir en el filtro de DNI
    entry_dni.bind("<KeyRelease>", lambda e: formatear_dni(entry_dni))

    # --- Frame principal ---
    frame = ttk.Frame(ventana, padding=10)
    frame.pack(expand=True, fill="both")

    columnas = ("ID", "Nombre", "DNI", "Teléfono", "Provincia", "Localidad", "Dirección", "Nacionalidad", "Es Jefe")
    tree = ttk.Treeview(frame, columns=columnas, show="headings")

    # Configurar encabezados
    for col in columnas:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    # Scrollbar vertical
    scrollbar_y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar_y.set)
    scrollbar_y.pack(side="right", fill="y")
    tree.pack(expand=True, fill="both")

    # --- Función para cargar empleados con filtros ---
    def cargar_empleados():
        for fila in tree.get_children():
            tree.delete(fila)

        nombre = entry_nombre.get().strip()
        dni = entry_dni.get().strip().replace(".", "")
        provincia = entry_provincia.get().strip()
        nacionalidad = entry_nacionalidad.get().strip()
        es_jefe = var_es_jefe.get()

        query = "SELECT * FROM empleado WHERE 1=1"
        params = []

        if nombre:
            query += " AND nombre LIKE %s"
            params.append(f"%{nombre}%")
        if dni:
            # Comparación flexible: quita los puntos en la base antes de comparar
            query += " AND REPLACE(dni, '.', '') LIKE %s"
            params.append(f"%{dni}%")
        if provincia:
            query += " AND provincia LIKE %s"
            params.append(f"%{provincia}%")
        if nacionalidad:
            query += " AND nacionalidad LIKE %s"
            params.append(f"%{nacionalidad}%")
        if es_jefe:
            query += " AND es_jefe = TRUE"

        empleados = db.execute(query, tuple(params), fetchall=True)

        if not empleados:
            messagebox.showinfo("Sin resultados", "No se encontraron empleados con esos filtros.")
            return

        for emp in empleados:
            # Formatea el DNI antes de mostrarlo
            dni_mostrado = emp.get("dni")
            if dni_mostrado and dni_mostrado.isdigit():
                partes = []
                while dni_mostrado:
                    partes.insert(0, dni_mostrado[-3:])
                    dni_mostrado = dni_mostrado[:-3]
                dni_mostrado = ".".join(partes)

            tree.insert(
                "",
                "end",
                values=(
                    emp.get("id"),
                    emp.get("nombre"),
                    dni_mostrado,
                    emp.get("telefono"),
                    emp.get("provincia"),
                    emp.get("localidad"),
                    emp.get("direccion"),
                    emp.get("nacionalidad"),
                    "Sí" if emp.get("es_jefe") else "No"
                )
            )


    # --- Función para editar empleado ---
    def editar_empleado():
        seleccionado = tree.selection()
        if not seleccionado:
            messagebox.showwarning("Editar", "Seleccione un empleado para editar.")
            return
        emp_id = tree.item(seleccionado[0])["values"][0]
        emp_data = empleado_obj.leer(emp_id)
        if not emp_data:
            messagebox.showerror("Error", "Empleado no encontrado.")
            return

        edit_win = tk.Toplevel(ventana)
        edit_win.title(f"Editar Empleado ID {emp_id}")
        edit_win.geometry("400x500")
        edit_win.transient(ventana)

        campos = ["nombre", "dni", "telefono", "provincia", "localidad", "direccion", "nacionalidad", "es_jefe"]
        entries = {}

        for i, campo in enumerate(campos):
            tk.Label(edit_win, text=campo.capitalize() + ":").grid(row=i, column=0, padx=10, pady=5, sticky="e")
            if campo == "es_jefe":
                var = tk.IntVar(value=1 if emp_data.get(campo) else 0)
                chk = tk.Checkbutton(edit_win, variable=var)
                chk.grid(row=i, column=1, padx=10, pady=5, sticky="w")
                entries[campo] = var
            else:
                ent = tk.Entry(edit_win)
                valor = emp_data.get(campo, "")
                if campo == "dni" and valor and valor.isdigit():
                    # Mostrar DNI formateado
                    partes = []
                    while valor:
                        partes.insert(0, valor[-3:])
                        valor = valor[:-3]
                    valor = ".".join(partes)
                ent.insert(0, valor)
                ent.grid(row=i, column=1, padx=10, pady=5, sticky="w")
                entries[campo] = ent

                if campo == "dni":
                    ent.bind("<KeyRelease>", lambda e, w=ent: formatear_dni(w))

        def guardar_cambios():
            datos_actualizados = {}
            for campo, widget in entries.items():
                if campo == "es_jefe":
                    datos_actualizados[campo] = bool(widget.get())
                else:
                    valor = widget.get()
                    if campo == "dni":
                        valor = valor.replace(".", "")  # Guardar DNI sin puntos
                    datos_actualizados[campo] = valor

            empleado_obj.actualizar(emp_id, **datos_actualizados)
            messagebox.showinfo("Éxito", "Empleado actualizado correctamente.")
            edit_win.destroy()
            cargar_empleados()

        ttk.Button(edit_win, text="Guardar", command=guardar_cambios).grid(
            row=len(campos), column=0, columnspan=2, pady=15
        )

    # --- Función para eliminar ---
    def eliminar_empleado():
        seleccionado = tree.selection()
        if not seleccionado:
            messagebox.showwarning("Eliminar", "Seleccione un empleado para eliminar.")
            return
        emp_id = tree.item(seleccionado[0])["values"][0]
        if messagebox.askyesno("Eliminar", f"¿Seguro que quieres eliminar el empleado ID {emp_id}?"):
            empleado_obj.eliminar(emp_id)
            cargar_empleados()

    # --- Botones ---
    boton_frame = ttk.Frame(ventana, padding=10)
    boton_frame.pack(fill="x")

    ttk.Button(filtro_frame, text="Buscar", command=cargar_empleados).grid(row=0, column=9, padx=10, pady=5)
    ttk.Button(filtro_frame, text="Limpiar", command=lambda: [
        entry_nombre.delete(0, tk.END),
        entry_dni.delete(0, tk.END),
        entry_provincia.delete(0, tk.END),
        entry_nacionalidad.delete(0, tk.END),
        var_es_jefe.set(False),
        cargar_empleados()
    ]).grid(row=0, column=10, padx=5, pady=5)

    ttk.Button(boton_frame, text="Editar", command=editar_empleado).pack(side="left", padx=5, pady=5)
    ttk.Button(boton_frame, text="Eliminar", command=eliminar_empleado).pack(side="left", padx=5, pady=5)
    ttk.Button(boton_frame, text="Refrescar", command=cargar_empleados).pack(side="left", padx=5, pady=5)
    ttk.Button(boton_frame, text="Cerrar", command=ventana.destroy).pack(side="right", padx=10, pady=5)

    # Cargar lista inicial
    cargar_empleados()
    ventana.bind("<Escape>", lambda e: ventana.destroy())
