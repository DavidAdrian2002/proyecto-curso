class Puesto:
    def __init__(self, db):
        self.db = db

    def crear(self, nombre):
        query = "INSERT INTO puesto (nombre) VALUES (%s)"
        cursor = self.db.execute(query, (nombre,))
        return cursor.lastrowid if cursor else None

    def leer(self, puesto_id):
        cursor = self.db.execute("SELECT * FROM puesto WHERE id = %s", (puesto_id,))
        return cursor.fetchone() if cursor else None

    def actualizar(self, puesto_id, nombre):
        query = "UPDATE puesto SET nombre = %s WHERE id = %s"
        cursor = self.db.execute(query, (nombre, puesto_id))
        return bool(cursor)

    def eliminar(self, puesto_id):
        cursor = self.db.execute("DELETE FROM puesto WHERE id = %s", (puesto_id,))
        return bool(cursor)

    def listar(self):
        cursor = self.db.execute("SELECT * FROM puesto")
        return cursor.fetchall() if cursor else []
