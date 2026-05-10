from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Paciente:
    id: str
    nombre: str
    apellido: str
    genero: str
    fecha_nacimiento: str
    alta: bool = True

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=str(data.get("_id", "")),
            nombre=data.get("nombre", ""),
            apellido=data.get("apellido", data.get("apellidos", "")),
            genero=data.get("género", data.get("genero", "")),
            fecha_nacimiento=formatear_fecha(data.get("fechaNacimiento", data.get("fecha_nacimiento", ""))),
            alta=data.get("alta", True),
        )

    def to_dict(self) -> dict:
        return {
            "_id": self.id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "género": self.genero,
            "fechaNacimiento": self.fecha_nacimiento,
            "alta": self.alta,
        }


def formatear_fecha(fecha):
    if isinstance(fecha, datetime):
        return fecha.strftime("%Y-%m-%d")

    if isinstance(fecha, dict):
        valor = fecha.get("$date")

        if isinstance(valor, str):
            return valor[:10]

        if isinstance(valor, dict) and "$numberLong" in valor:
            milisegundos = int(valor["$numberLong"])
            segundos = milisegundos / 1000
            return datetime.fromtimestamp(segundos, tz=timezone.utc).strftime("%Y-%m-%d")

    if isinstance(fecha, str):
        if "T" in fecha:
            return fecha[:10]
        return fecha

    return "Fecha no disponible"
