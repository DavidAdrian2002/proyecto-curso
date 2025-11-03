# ventanas/ver_cuadrilla.py

import tkinter as tk
from tkinter import ttk, messagebox
from clases.cuadrilla import Cuadrilla
from db import Database

def ventana_ver_cuadrillas(root):
    ventana = tk.Toplevel(root)
    ventana.title("Ver Cuadrillas")
    ventana.state("zoomed")  # maximizada
    ventana.transient(root)

    db = Database()
    cuadrilla_obj = Cuadrilla(db)

    # --- Frame principal ---
    frame = ttk.Frame(ventana, padding=10)
    frame.pack(expand=True, fill="both")

    # Columnas: ID, Nombre, Cantidad de empleados
    columnas = ("ID", "Nombre", "Cantidad")
    tree = ttk.Treeview(frame, columns=columnas, show="headings")
    for col in columnas:
        tree.heading(col, text=col)
        tree.column(col, width=150, anchor="center")

    # Scrollbar vertical
    scrollbar_y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar_y.set)
    scrollbar_y.pack(side="right", fill="y")
    tree.pack(expand=True, fill="both")

    # --- Función para cargar cuadrillas ---
    def cargar_cuadrillas():
        for fila in tree.get_children():
            tree.delete(fila)

        try:
            query = """
                SELECT c.id, c.nombre, COUNT(e.id) as cantidad
                FROM cuadrilla c
                LEFT JOIN empleado e ON e.cuadrilla_id = c.id
                GROUP BY c.id, c.nombre
                ORDER BY c.nombre
            """
            cuadrillas = db.execute(query, fetchall=True) or []

            for c in cuadrillas:
                tree.insert("", "end", values=(c["id"], c["nombre"], c["cantidad"]))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las cuadrillas.\n{e}")

    # --- Función para eliminar cuadrilla ---
    def eliminar_cuadrilla():
        seleccionado = tree.selection()
        if not seleccionado:
            messagebox.showwarning("Eliminar", "Seleccione una cuadrilla para eliminar.")
            return
        c_id = tree.item(seleccionado[0])["values"][0]
        if messagebox.askyesno("Eliminar", f"¿Seguro que quieres eliminar la cuadrilla ID {c_id}?"):
            cuadrilla_obj.eliminar(c_id)
            cargar_cuadrillas()

    # --- Función para asignar empleados ---
    def asignar_empleados():
        seleccionado = tree.selection()
        if not seleccionado:
            messagebox.showwarning("Asignar empleados", "Seleccione una cuadrilla.")
            return
        c_id = tree.item(seleccionado[0])["values"][0]
        c_nombre = tree.item(seleccionado[0])["values"][1]

        asignar_win = tk.Toplevel(ventana)
        asignar_win.title(f"Asignar empleados a {c_nombre}")
        asignar_win.geometry("500x400")
        asignar_win.transient(ventana)

        frame_empleados = ttk.Frame(asignar_win, padding=10)
        frame_empleados.pack(expand=True, fill="both")

        emp_tree = ttk.Treeview(frame_empleados, columns=("ID", "Nombre", "Asignado"), show="headings")
        emp_tree.heading("ID", text="ID")
        emp_tree.heading("Nombre", text="Nombre")
        emp_tree.heading("Asignado", text="Asignado")
        emp_tree.column("ID", width=50, anchor="center")
        emp_tree.column("Nombre", width=300, anchor="w")
        emp_tree.column("Asignado", width=100, anchor="center")
        emp_tree.pack(expand=True, fill="both", side="left")

        scrollbar_y_emp = ttk.Scrollbar(frame_empleados, orient="vertical", command=emp_tree.yview)
        emp_tree.configure(yscroll=scrollbar_y_emp.set)
        scrollbar_y_emp.pack(side="right", fill="y")

        empleados = db.execute("SELECT id, nombre, cuadrilla_id FROM empleado ORDER BY nombre", fetchall=True) or []
        for e in empleados:
            asignado = "Sí" if e["cuadrilla_id"] == c_id else "No"
            emp_tree.insert("", "end", values=(e["id"], e["nombre"], asignado))

        def toggle_asignacion():
            seleccionado_emp = emp_tree.selection()
            if not seleccionado_emp:
                return
            emp_id = emp_tree.item(seleccionado_emp[0])["values"][0]
            asignado_actual = emp_tree.item(seleccionado_emp[0])["values"][2]

            if asignado_actual == "Sí":
                db.execute("UPDATE empleado SET cuadrilla_id = NULL WHERE id = %s", (emp_id,))
                emp_tree.item(seleccionado_emp[0], values=(emp_id, emp_tree.item(seleccionado_emp[0])["values"][1], "No"))
            else:
                db.execute("UPDATE empleado SET cuadrilla_id = %s WHERE id = %s", (c_id, emp_id))
                emp_tree.item(seleccionado_emp[0], values=(emp_id, emp_tree.item(seleccionado_emp[0])["values"][1], "Sí"))

        ttk.Button(asignar_win, text="Alternar asignación", command=toggle_asignacion).pack(pady=10)
        ttk.Button(asignar_win, text="Cerrar", command=lambda:[asignar_win.destroy(), cargar_cuadrillas()]).pack(pady=5)

    # --- Función para ver empleados asignados con doble clic ---
    def ver_empleados_asignados(event):
        seleccionado = tree.selection()
        if not seleccionado:
            return
        c_id = tree.item(seleccionado[0])["values"][0]
        c_nombre = tree.item(seleccionado[0])["values"][1]

        ver_win = tk.Toplevel(ventana)
        ver_win.title(f"Empleados en {c_nombre}")
        ver_win.geometry("400x400")
        ver_win.transient(ventana)

        frame_empleados = ttk.Frame(ver_win, padding=10)
        frame_empleados.pack(expand=True, fill="both")

        emp_tree = ttk.Treeview(frame_empleados, columns=("ID", "Nombre"), show="headings")
        emp_tree.heading("ID", text="ID")
        emp_tree.heading("Nombre", text="Nombre")
        emp_tree.column("ID", width=50, anchor="center")
        emp_tree.column("Nombre", width=300, anchor="w")
        emp_tree.pack(expand=True, fill="both", side="left")

        scrollbar_y_emp = ttk.Scrollbar(frame_empleados, orient="vertical", command=emp_tree.yview)
        emp_tree.configure(yscroll=scrollbar_y_emp.set)
        scrollbar_y_emp.pack(side="right", fill="y")

        empleados = db.execute(
            "SELECT id, nombre FROM empleado WHERE cuadrilla_id = %s ORDER BY nombre", 
            (c_id,),
            fetchall=True
        ) or []

        for e in empleados:
            emp_tree.insert("", "end", values=(e["id"], e["nombre"]))

        ttk.Button(ver_win, text="Cerrar", command=ver_win.destroy).pack(pady=10)

    # --- Asociar doble clic ---
    tree.bind("<Double-1>", ver_empleados_asignados)

    # --- Botones ---
    boton_frame = ttk.Frame(ventana, padding=10)
    boton_frame.pack(fill="x")

    ttk.Button(boton_frame, text="Asignar empleados", command=asignar_empleados).pack(side="left", padx=5)
    ttk.Button(boton_frame, text="Eliminar", command=eliminar_cuadrilla).pack(side="left", padx=5)
    ttk.Button(boton_frame, text="Refrescar", command=cargar_cuadrillas).pack(side="left", padx=5)
    ttk.Button(boton_frame, text="Cerrar", command=ventana.destroy).pack(side="right", padx=10)

    cargar_cuadrillas()
    ventana.bind("<Escape>", lambda e: ventana.destroy())
