from mysql.connector import MySQLConnection
from models.alumno_model import Alumno

class AlumnoRepository:
    def __init__(self, conexion: MySQLConnection):
        self.conexion = conexion

    def registrar(self, alumno : Alumno):
        sql = """
        INSERT INTO alumnos(alumno, materia, nota)
        VALUES (%s, %s, %s);
        """
        args = (alumno.nombre, alumno.materia, alumno.nota)
        cursor = None

        try:
            cursor = self.conexion.cursor()
            cursor.execute(sql, args)

            if cursor.lastrowid:
                return cursor.lastrowid

        finally:
            if cursor is not None:
                cursor.close()

    def listar(self):
        sql = """
        SELECT *
        FROM alumnos;
        """
        cursor = None

        try:
            cursor = self.conexion.cursor()
            cursor.execute(sql)
            alumnos = cursor.fetchall()

            if alumnos:
                return [
                    Alumno(alumno[0], alumno[1], alumno[2], alumno[3])
                    for alumno in alumnos
                ]
        finally:
            if cursor is not None:
                cursor.close()