class Cobertura:
    def __init__(self, db):
        self.db = db

    def crear(self, nombre):
        query = "INSERT INTO cobertura (nombre) VALUES (%s)"
        cursor = self.db.execute(query, (nombre,))
        return cursor.lastrowid if cursor else None

    def leer(self, cobertura_id):
        cursor = self.db.execute("SELECT * FROM cobertura WHERE id = %s", (cobertura_id,))
        return cursor.fetchone() if cursor else None

    def actualizar(self, cobertura_id, nombre):
        query = "UPDATE cobertura SET nombre = %s WHERE id = %s"
        cursor = self.db.execute(query, (nombre, cobertura_id))
        return bool(cursor)

    def eliminar(self, cobertura_id):
        cursor = self.db.execute("DELETE FROM cobertura WHERE id = %s", (cobertura_id,))
        return bool(cursor)

    def listar(self):
        cursor = self.db.execute("SELECT * FROM cobertura")
        return cursor.fetchall() if cursor else []
