from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Tension:
    id: str
    id_paciente: str
    sistolica: int
    diastolica: int
    metodo: str
    sitio: str
    brazalete: str
    dispositivo: str
    estado: str
    fecha: str
    valoracion: str
    valor_en_rango: bool

    @classmethod
    def from_dict(cls, data: dict):
        valores = data.get("valores", {})

        return cls(
            id=str(data.get("_id", "")),
            id_paciente=str(data.get("id_paciente", "")),
            sistolica=valores.get("sistolica", 0),
            diastolica=valores.get("diastolica", 0),
            metodo=valores.get("metodo", ""),
            sitio=valores.get("sitio", ""),
            brazalete=valores.get("brazalete", ""),
            dispositivo=valores.get("dispositivo", ""),
            estado=data.get("estado", ""),
            fecha=formatear_fecha(data.get("fecha", "")),
            valoracion=data.get("valoracion", ""),
            valor_en_rango=data.get("valor_en_rango", False),
        )

    def to_dict(self) -> dict:
        return {
            "_id": self.id,
            "id_paciente": self.id_paciente,
            "valores": {
                "sistolica": self.sistolica,
                "diastolica": self.diastolica,
                "metodo": self.metodo,
                "sitio": self.sitio,
                "brazalete": self.brazalete,
                "dispositivo": self.dispositivo,
            },
            "estado": self.estado,
            "fecha": self.fecha,
            "valoracion": self.valoracion,
            "valor_en_rango": self.valor_en_rango,
        }


def formatear_fecha(fecha):
    if isinstance(fecha, datetime):
        return fecha.strftime("%Y-%m-%d %H:%M")

    if isinstance(fecha, dict):
        valor = fecha.get("$date")

        if isinstance(valor, str):
            return valor.replace("T", " ")[:16]

        if isinstance(valor, dict) and "$numberLong" in valor:
            milisegundos = int(valor["$numberLong"])
            segundos = milisegundos / 1000
            return datetime.fromtimestamp(segundos, tz=timezone.utc).strftime("%Y-%m-%d %H:%M")

    if isinstance(fecha, str):
        return fecha.replace("T", " ")[:16]

    return "Fecha no disponible"
