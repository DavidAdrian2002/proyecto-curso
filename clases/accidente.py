class Accidente:
    def __init__(self, db):
        self.db = db

    def crear(self, empleado_id, fecha, descripcion=None, tipo_lesion=None, estado='Abierto'):
        query = """
        INSERT INTO accidente (empleado_id, fecha, descripcion, tipo_lesion, estado)
        VALUES (%s, %s, %s, %s, %s)
        """
        params = (empleado_id, fecha, descripcion, tipo_lesion, estado)
        cursor = self.db.execute(query, params)
        return cursor.lastrowid if cursor else None

    def leer(self, accidente_id):
        cursor = self.db.execute("SELECT * FROM accidente WHERE id = %s", (accidente_id,))
        return cursor.fetchone() if cursor else None

    def actualizar(self, accidente_id, **kwargs):
        campos = []
        valores = []
        for key, value in kwargs.items():
            campos.append(f"{key} = %s")
            valores.append(value)
        valores.append(accidente_id)
        query = f"UPDATE accidente SET {', '.join(campos)} WHERE id = %s"
        cursor = self.db.execute(query, tuple(valores))
        return bool(cursor)

    def eliminar(self, accidente_id):
        cursor = self.db.execute("DELETE FROM accidente WHERE id = %s", (accidente_id,))
        return bool(cursor)

    def listar(self):
        cursor = self.db.execute("SELECT * FROM accidente")
        return cursor.fetchall() if cursor else []
