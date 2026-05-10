from pathlib import Path
from uuid import uuid4
from datetime import datetime
import json

from proyecto.models.tension_models import Tension


BASE_DIR = Path(__file__).resolve().parents[2]
TENSIONES_JSON = BASE_DIR / "data" / "tensiones.json"


class TensionRepository:
    def __init__(self, db):
        self.collection = db.get_collection("tensiones")
        self.cargar_json_si_mongo_esta_vacio()

    def cargar_json_si_mongo_esta_vacio(self):
        if self.collection.count_documents({}) == 0 and TENSIONES_JSON.exists():
            with TENSIONES_JSON.open("r", encoding="utf-8") as file:
                tensiones = json.load(file)

            tensiones_limpias = []

            for tension in tensiones:
                tensiones_limpias.append({
                    "_id": str(tension.get("_id")),
                    "id_paciente": str(tension.get("id_paciente", "")),
                    "valores": tension.get("valores", {}),
                    "estado": tension.get("estado", ""),
                    "fecha": self.convertir_fecha(tension.get("fecha")),
                    "valoracion": tension.get("valoracion", ""),
                    "valor_en_rango": tension.get("valor_en_rango", False),
                })

            if tensiones_limpias:
                self.collection.insert_many(tensiones_limpias)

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
                return datetime.fromisoformat(fecha.replace("Z", "+00:00")).replace(tzinfo=None)
            except ValueError:
                try:
                    return datetime.strptime(fecha[:10], "%Y-%m-%d")
                except ValueError:
                    return fecha

        return fecha

    def listar(self):
        tensiones = self.collection.find().sort("fecha", -1)
        return [Tension.from_dict(tension) for tension in tensiones]

    def listar_por_paciente(self, paciente_id: str):
        tensiones = self.collection.find({"id_paciente": paciente_id}).sort("fecha", -1)
        return [Tension.from_dict(tension) for tension in tensiones]

    def crear(self, datos: dict):
        sistolica = datos["sistolica"]
        diastolica = datos["diastolica"]

        nueva_tension = {
            "_id": str(uuid4()),
            "id_paciente": datos["id_paciente"],
            "valores": {
                "sistolica": sistolica,
                "diastolica": diastolica,
                "metodo": datos["metodo"],
                "sitio": datos["sitio"],
                "brazalete": datos["brazalete"],
                "dispositivo": datos["dispositivo"],
            },
            "estado": datos["estado"],
            "fecha": datetime.strptime(datos["fecha"], "%Y-%m-%d"),
            "valoracion": datos["valoracion"],
            "valor_en_rango": sistolica < 130 and diastolica < 85,
        }

        self.collection.insert_one(nueva_tension)

        return Tension.from_dict(nueva_tension)

    def eliminar(self, tension_id: str):
        self.collection.delete_one({"_id": tension_id})

    def eliminar_por_paciente(self, paciente_id: str):
        self.collection.delete_many({"id_paciente": paciente_id})
