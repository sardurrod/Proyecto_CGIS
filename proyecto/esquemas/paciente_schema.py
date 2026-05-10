from datetime import datetime, date

from pydantic import BaseModel, Field, ValidationError, field_validator


class PacienteCreate(BaseModel):
    nombre: str = Field(min_length=1)
    apellido: str = Field(min_length=1)
    genero: str
    fecha_nacimiento: str

    @field_validator("nombre", "apellido", mode="before")
    @classmethod
    def limpiar_texto(cls, valor):
        if isinstance(valor, str):
            valor = valor.strip()

        if not valor:
            raise ValueError("Este campo no puede estar vacío.")

        return valor

    @field_validator("genero")
    @classmethod
    def validar_genero(cls, valor):
        generos_validos = ["masculino", "femenino", "otro"]

        if valor not in generos_validos:
            raise ValueError("El género debe ser masculino, femenino u otro.")

        return valor

    @field_validator("fecha_nacimiento")
    @classmethod
    def validar_fecha_nacimiento(cls, valor):
        try:
            fecha = datetime.strptime(valor, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("La fecha debe tener formato YYYY-MM-DD.")

        if fecha > date.today():
            raise ValueError("La fecha de nacimiento no puede ser futura.")

        return valor


def formatear_errores(error: ValidationError):
    mensajes = []

    for err in error.errors():
        campo = err["loc"][0]
        mensaje = err["msg"]

        mensajes.append(f"{campo}: {mensaje}")

    return "\n".join(mensajes)


def validar_paciente(nombre: str, apellido: str, genero: str, fecha_nacimiento: str) -> dict:
    try:
        paciente = PacienteCreate(
            nombre=nombre,
            apellido=apellido,
            genero=genero,
            fecha_nacimiento=fecha_nacimiento,
        )

        return {
            "nombre": paciente.nombre,
            "apellido": paciente.apellido,
            "género": paciente.genero,
            "fechaNacimiento": paciente.fecha_nacimiento,
        }

    except ValidationError as error:
        raise ValueError(formatear_errores(error))
