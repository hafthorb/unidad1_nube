from repositories.alumno_repository import AlumnoRepository
from models.alumno_model import Alumno

class AlumnoService:
    def __init__(self, repository: AlumnoRepository):
        self.repository = repository

    def registrar(self, nombre: str, materia: str, nota: float):

        if not nombre:
            raise ValueError("El campo nombre es obligatorio")

        if not materia:
            raise ValueError("El campo materia es obligatorio")

        if not nota:
            raise ValueError("El campo nota es obligatorio")

        alumno = Alumno(nombre=nombre.lower().strip(), 
                        materia=materia.lower().strip(),
                        nota=nota)

        return self.repository.registrar(alumno)

    def listar(self):
        return self.repository.listar()