class Empleado:
    def __init__(self, db):
        self.db = db

    def crear(self, nombre, dni, puesto_id=None, cuadrilla_id=None, es_jefe=False, cobertura_id=None,
               telefono=None, provincia=None, localidad=None, direccion=None, nacionalidad=None):
        """
        Crea un nuevo empleado en la base de datos y devuelve su ID.
        """
        query = """
        INSERT INTO empleado 
            (nombre, dni, puesto_id, cuadrilla_id, es_jefe, cobertura_id,
             telefono, provincia, localidad, direccion, nacionalidad)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            nombre, dni, puesto_id, cuadrilla_id, es_jefe, cobertura_id,
            telefono, provincia, localidad, direccion, nacionalidad
        )
        return self.db.execute(query, params)

    def leer(self, empleado_id):
        """
        Devuelve los datos de un empleado por su ID.
        """
        query = "SELECT * FROM empleado WHERE id = %s"
        return self.db.execute(query, (empleado_id,), fetchone=True)

    def actualizar(self, empleado_id, **kwargs):
        """
        Actualiza los datos de un empleado según los campos pasados en kwargs.
        Ejemplo: actualizar(5, nombre='Juan', telefono='12345')
        """
        if not kwargs:
            return False

        # Genera dinámicamente los campos a actualizar
        campos = ", ".join(f"{k} = %s" for k in kwargs.keys())
        valores = list(kwargs.values()) + [empleado_id]

        query = f"UPDATE empleado SET {campos} WHERE id = %s"
        return self.db.execute(query, tuple(valores))

    def eliminar(self, empleado_id):
        """
        Elimina un empleado de la base de datos por su ID.
        """
        query = "DELETE FROM empleado WHERE id = %s"
        return self.db.execute(query, (empleado_id,))

    def listar(self):
        """
        Devuelve una lista con todos los empleados.
        """
        query = "SELECT * FROM empleado"
        return self.db.execute(query, fetchall=True) or []
