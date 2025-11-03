class Zona:
    def __init__(self, db):
        self.db = db

    def crear(self, nombre, descripcion=None, coordenadas=None):
        query = "INSERT INTO zona (nombre, descripcion, coordenadas) VALUES (%s, %s, %s)"
        cursor = self.db.execute(query, (nombre, descripcion, coordenadas))
        return cursor.lastrowid if cursor else None

    def leer(self, zona_id):
        cursor = self.db.execute("SELECT * FROM zona WHERE id = %s", (zona_id,))
        return cursor.fetchone() if cursor else None

    def actualizar(self, zona_id, **kwargs):
        campos = []
        valores = []
        for key, value in kwargs.items():
            campos.append(f"{key} = %s")
            valores.append(value)
        valores.append(zona_id)
        set_clause = ", ".join(campos)
        query = f"UPDATE zona SET {set_clause} WHERE id = %s"
        cursor = self.db.execute(query, tuple(valores))
        return bool(cursor)

    def eliminar(self, zona_id):
        cursor = self.db.execute("DELETE FROM zona WHERE id = %s", (zona_id,))
        return bool(cursor)

    def listar(self):
        cursor = self.db.execute("SELECT * FROM zona")
        return cursor.fetchall() if cursor else []
