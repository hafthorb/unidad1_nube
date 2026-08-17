class Alumno:
    def __init__(self, alumno_id : int | None = None,
                 nombre: str = "", materia: str = "", 
                 nota: float | None = None):
        self.alumno_id = alumno_id
        self.nombre = nombre
        self.materia = materia
        self.nota = nota