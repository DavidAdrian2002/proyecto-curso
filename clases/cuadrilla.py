class Cuadrilla:
    def __init__(self, db):
        self.db = db

    def crear(self, nombre, zona_id=None):
        """
        Crea una nueva cuadrilla en la base de datos y devuelve su ID.
        """
        query = "INSERT INTO cuadrilla (nombre, zona_id) VALUES (%s, %s)"
        params = (nombre, zona_id)
        return self.db.execute(query, params)

    def leer(self, cuadrilla_id):
        """
        Devuelve una cuadrilla por su ID.
        """
        query = "SELECT * FROM cuadrilla WHERE id = %s"
        return self.db.execute(query, (cuadrilla_id,), fetchone=True)

    def actualizar(self, cuadrilla_id, **kwargs):
        """
        Actualiza los datos de una cuadrilla según los campos pasados.
        Ejemplo: actualizar(2, nombre='Cuadrilla Norte', zona_id=3)
        """
        if not kwargs:
            return False

        campos = ", ".join(f"{k} = %s" for k in kwargs.keys())
        valores = list(kwargs.values()) + [cuadrilla_id]

        query = f"UPDATE cuadrilla SET {campos} WHERE id = %s"
        return self.db.execute(query, tuple(valores))

    def eliminar(self, cuadrilla_id):
        """
        Elimina una cuadrilla por su ID.
        """
        query = "DELETE FROM cuadrilla WHERE id = %s"
        return self.db.execute(query, (cuadrilla_id,))

    def listar(self, **filtros):
        """
        Devuelve una lista de cuadrillas. 
        Si se pasan filtros, los aplica dinámicamente.
        Ejemplo:
            listar() -> todas
            listar(zona_id=2) -> solo cuadrillas de esa zona
        """
        query = "SELECT * FROM cuadrilla WHERE 1=1"
        params = []

        for campo, valor in filtros.items():
            query += f" AND {campo} = %s"
            params.append(valor)

        return self.db.execute(query, tuple(params), fetchall=True) or []
