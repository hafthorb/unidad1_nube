import mysql.connector as mysql

class ConexionDB:
    def __init__(self):
        self.host = "db"
        self.user = "root"
        self.password = "123456"
        self.database = "alumnos"

    def crear_conexion(self):
        return mysql.connect(
            host = self.host,
            user = self.user,
            password = self.password,
            database = self.database
        )