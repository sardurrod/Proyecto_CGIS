from datetime import datetime, date

from pydantic import BaseModel, Field, ValidationError, field_validator


class TensionCreate(BaseModel):
    id_paciente: str = Field(min_length=1)
    sistolica: int = Field(gt=0)
    diastolica: int = Field(gt=0)
    metodo: str = Field(min_length=1)
    sitio: str = Field(min_length=1)
    brazalete: str = Field(min_length=1)
    dispositivo: str = Field(min_length=1)
    estado: str = Field(min_length=1)
    fecha: str
    valoracion: str = Field(min_length=1)

    @field_validator(
        "id_paciente",
        "metodo",
        "sitio",
        "brazalete",
        "dispositivo",
        "estado",
        "valoracion",
        mode="before"
    )
    @classmethod
    def limpiar_texto(cls, valor):
        if isinstance(valor, str):
            valor = valor.strip()

        if not valor:
            raise ValueError("Este campo no puede estar vacío.")

        return valor

    @field_validator("sistolica")
    @classmethod
    def validar_sistolica(cls, valor):
        if valor < 50 or valor > 250:
            raise ValueError("La sistólica debe estar entre 50 y 250.")

        return valor

    @field_validator("diastolica")
    @classmethod
    def validar_diastolica(cls, valor):
        if valor < 30 or valor > 150:
            raise ValueError("La diastólica debe estar entre 30 y 150.")

        return valor

    @field_validator("fecha")
    @classmethod
    def validar_fecha(cls, valor):
        try:
            fecha = datetime.strptime(valor, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("La fecha debe tener formato YYYY-MM-DD.")

        if fecha > date.today():
            raise ValueError("La fecha de la tensión no puede ser futura.")

        return valor


def formatear_errores(error: ValidationError):
    mensajes = []

    for err in error.errors():
        campo = err["loc"][0]
        mensaje = err["msg"]

        mensajes.append(f"{campo}: {mensaje}")

    return "\n".join(mensajes)


def validar_tension(
    id_paciente: str,
    sistolica: str,
    diastolica: str,
    metodo: str,
    sitio: str,
    brazalete: str,
    dispositivo: str,
    estado: str,
    fecha: str,
    valoracion: str,
) -> dict:
    try:
        tension = TensionCreate(
            id_paciente=id_paciente,
            sistolica=sistolica,
            diastolica=diastolica,
            metodo=metodo,
            sitio=sitio,
            brazalete=brazalete,
            dispositivo=dispositivo,
            estado=estado,
            fecha=fecha,
            valoracion=valoracion,
        )

        return {
            "id_paciente": tension.id_paciente,
            "sistolica": tension.sistolica,
            "diastolica": tension.diastolica,
            "metodo": tension.metodo,
            "sitio": tension.sitio,
            "brazalete": tension.brazalete,
            "dispositivo": tension.dispositivo,
            "estado": tension.estado,
            "fecha": tension.fecha,
            "valoracion": tension.valoracion,
        }

    except ValidationError as error:
        raise ValueError(formatear_errores(error))
