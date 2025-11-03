import mysql.connector
from mysql.connector import Error

class Database:
    def __init__(self, host='localhost', user='root', password='tecnica2019', database='gestion_empleados'):
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user='root',
                password='tecnica2019',
                database='gestion_empleados'
            )
            print("Conexión a la base de datos exitosa.")
        except Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            self.conn = None

    def execute(self, query, params=None, fetchone=False, fetchall=False):
        """
        Ejecuta una consulta SQL.
        - Si fetchone=True, devuelve un solo registro como dict.
        - Si fetchall=True, devuelve todos los registros como lista de dicts.
        - Si es una consulta de modificación (INSERT/UPDATE/DELETE), devuelve el lastrowid.
        """
        if not self.conn:
            print("No hay conexión a la base de datos.")
            return None

        cursor = self.conn.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            if query.strip().upper().startswith("SELECT"):
                if fetchone:
                    return cursor.fetchone()
                if fetchall:
                    return cursor.fetchall()
                return None
            else:
                self.conn.commit()
                return cursor.lastrowid
        except Error as e:
            print(f"Error en la consulta: {e}")
            self.conn.rollback()
            return None
        finally:
            cursor.close()

    def close(self):
        if self.conn:
            self.conn.close()
            print("Conexión a la base de datos cerrada.")
