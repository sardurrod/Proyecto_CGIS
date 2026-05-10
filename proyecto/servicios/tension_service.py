from proyecto.dependencias.conexion_db import get_db
from proyecto.esquemas.tension_schema import validar_tension
from proyecto.repositorio.paciente_repository import PacienteRepository
from proyecto.repositorio.tension_repository import TensionRepository


class TensionService:
    def __init__(self, db=None):
        self.db = db or get_db()
        self.repository = TensionRepository(self.db)
        self.paciente_repository = PacienteRepository(self.db)

    def listar_tensiones(self):
        return self.repository.listar()

    def listar_tensiones_por_paciente(self, paciente_id: str):
        return self.repository.listar_por_paciente(paciente_id)

    def crear_tension(
        self,
        id_paciente: str,
        sistolica: str,
        diastolica: str,
        metodo: str,
        sitio: str,
        brazalete: str,
        dispositivo: str,
        estado: str,
        fecha: str,
        valoracion: str
    ):
        paciente = self.paciente_repository.obtener_por_id(id_paciente)

        if not paciente:
            raise ValueError("El paciente seleccionado no existe.")

        datos = validar_tension(
            id_paciente,
            sistolica,
            diastolica,
            metodo,
            sitio,
            brazalete,
            dispositivo,
            estado,
            fecha,
            valoracion
        )

        return self.repository.crear(datos)

    def eliminar_tension(self, tension_id: str):
        self.repository.eliminar(tension_id)