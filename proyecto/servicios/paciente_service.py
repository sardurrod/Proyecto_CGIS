from proyecto.dependencias.conexion_db import get_db
from proyecto.esquemas.paciente_schema import validar_paciente
from proyecto.repositorio.paciente_repository import PacienteRepository
from proyecto.repositorio.tension_repository import TensionRepository


class PacienteService:
    def __init__(self, db=None):
        self.db = db or get_db()
        self.repository = PacienteRepository(self.db)
        self.tension_repository = TensionRepository(self.db)

    def listar_pacientes(self):
        return self.repository.listar()

    def listar_pacientes_alta(self):
        return self.repository.listar_altas()

    def crear_paciente(self, nombre: str, apellido: str, genero: str, fecha_nacimiento: str):
        datos = validar_paciente(nombre, apellido, genero, fecha_nacimiento)
        return self.repository.crear(datos)

    def dar_alta(self, paciente_id: str):
        self.repository.cambiar_estado_alta(paciente_id, True)

    def dar_baja(self, paciente_id: str):
        self.repository.cambiar_estado_alta(paciente_id, False)

    def eliminar_paciente(self, paciente_id: str):
        self.tension_repository.eliminar_por_paciente(paciente_id)
        self.repository.eliminar(paciente_id)