class DocumentoEmpleado:
    def __init__(self, db):
        self.db = db

    def crear(self, empleado_id, nombre_documento, url):
        query = """
        INSERT INTO documento_empleado (empleado_id, nombre_documento, url)
        VALUES (%s, %s, %s)
        """
        cursor = self.db.execute(query, (empleado_id, nombre_documento, url))
        return cursor.lastrowid if cursor else None

    def leer(self, doc_id):
        cursor = self.db.execute("SELECT * FROM documento_empleado WHERE id = %s", (doc_id,))
        return cursor.fetchone() if cursor else None

    def actualizar(self, doc_id, **kwargs):
        campos = []
        valores = []
        for key, value in kwargs.items():
            campos.append(f"{key} = %s")
            valores.append(value)
        valores.append(doc_id)
        query = f"UPDATE documento_empleado SET {', '.join(campos)} WHERE id = %s"
        cursor = self.db.execute(query, tuple(valores))
        return bool(cursor)

    def eliminar(self, doc_id):
        cursor = self.db.execute("DELETE FROM documento_empleado WHERE id = %s", (doc_id,))
        return bool(cursor)

    def listar(self):
        cursor = self.db.execute("SELECT * FROM documento_empleado")
        return cursor.fetchall() if cursor else []
