from proyecto.servicios.paciente_service import PacienteService


class PacienteController:
    def __init__(self):
        self.service = PacienteService()

    def listar(self):
        return self.service.listar_pacientes()

    def listar_altas(self):
        return self.service.listar_pacientes_alta()

    def crear(self, nombre, apellido, genero, fecha_nacimiento):
        return self.service.crear_paciente(nombre, apellido, genero, fecha_nacimiento)

    def dar_alta(self, paciente_id):
        return self.service.dar_alta(paciente_id)

    def dar_baja(self, paciente_id):
        return self.service.dar_baja(paciente_id)

    def eliminar(self, paciente_id):
        return self.service.eliminar_paciente(paciente_id)
