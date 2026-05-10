from proyecto.servicios.tension_service import TensionService


class TensionController:
    def __init__(self):
        self.service = TensionService()

    def listar(self):
        return self.service.listar_tensiones()

    def listar_por_paciente(self, paciente_id):
        return self.service.listar_tensiones_por_paciente(paciente_id)

    def crear(self, id_paciente, sistolica, diastolica, metodo, sitio, brazalete, dispositivo, estado, fecha, valoracion):
        return self.service.crear_tension(
            id_paciente, sistolica, diastolica, metodo, sitio,
            brazalete, dispositivo, estado, fecha, valoracion
        )

    def eliminar(self, tension_id):
        return self.service.eliminar_tension(tension_id)
