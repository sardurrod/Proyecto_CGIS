from pathlib import Path
from uuid import uuid4
from datetime import datetime
import json

from proyecto.models.paciente_models import Paciente


BASE_DIR = Path(__file__).resolve().parents[2]
PACIENTES_JSON = BASE_DIR / "data" / "pacientes.json"


class PacienteRepository:
    def __init__(self, db):
        self.collection = db.get_collection("pacientes")
        self.cargar_json_si_mongo_esta_vacio()

    def cargar_json_si_mongo_esta_vacio(self):
        if self.collection.count_documents({}) == 0 and PACIENTES_JSON.exists():
            with PACIENTES_JSON.open("r", encoding="utf-8") as file:
                pacientes = json.load(file)

            pacientes_limpios = []

            for paciente in pacientes:
                pacientes_limpios.append({
                    "_id": str(paciente.get("_id")),
                    "nombre": paciente.get("nombre", ""),
                    "apellido": paciente.get("apellido", ""),
                    "género": paciente.get("género", paciente.get("genero", "")),
                    "fechaNacimiento": self.convertir_fecha(paciente.get("fechaNacimiento")),
                    "alta": paciente.get("alta", True),
                })

            if pacientes_limpios:
                self.collection.insert_many(pacientes_limpios)

    def convertir_fecha(self, fecha):
        if isinstance(fecha, datetime):
            return fecha

        if isinstance(fecha, dict):
            valor = fecha.get("$date")

            if isinstance(valor, str):
                return datetime.fromisoformat(valor.replace("Z", "+00:00")).replace(tzinfo=None)

            if isinstance(valor, dict) and "$numberLong" in valor:
                milisegundos = int(valor["$numberLong"])
                return datetime.fromtimestamp(milisegundos / 1000)

        if isinstance(fecha, str):
            try:
                return datetime.strptime(fecha[:10], "%Y-%m-%d")
            except ValueError:
                return fecha

        return fecha

    def listar(self):
        pacientes = self.collection.find().sort("nombre", 1)
        return [Paciente.from_dict(paciente) for paciente in pacientes]

    def listar_altas(self):
        pacientes = self.collection.find({"alta": {"$ne": False}}).sort("nombre", 1)
        return [Paciente.from_dict(paciente) for paciente in pacientes]

    def obtener_por_id(self, paciente_id: str):
        paciente = self.collection.find_one({"_id": paciente_id})

        if paciente:
            return Paciente.from_dict(paciente)

        return None

    def crear(self, datos: dict):
        nuevo_paciente = {
            "_id": str(uuid4()),
            "nombre": datos["nombre"],
            "apellido": datos["apellido"],
            "género": datos["género"],
            "fechaNacimiento": datetime.strptime(datos["fechaNacimiento"], "%Y-%m-%d"),
            "alta": True,
        }

        self.collection.insert_one(nuevo_paciente)

        return Paciente.from_dict(nuevo_paciente)

    def cambiar_estado_alta(self, paciente_id: str, alta: bool):
        self.collection.update_one(
            {"_id": paciente_id},
            {"$set": {"alta": alta}}
        )

    def eliminar(self, paciente_id: str):
        self.collection.delete_one({"_id": paciente_id})