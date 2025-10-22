from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json, os

app = FastAPI()

@app.get("/")

def home():
    return "Hello World"

@app.get("/estudiantes/{user_id}")
def read_user(user_id: int):
    return {"user_id": user_id}

@app.get("/search")
def search(q: str, limit: int = 10):
    return {"query": q, "limit": limit}

class Estudiante(BaseModel):
    id: int
    nombre: str
    email: str
    carrera: str
    semestre: int

DATA_FILE = "estudiantes.json"

#Cargar datos de JSON
def cargar_datos():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

#Guardar en JSON
def guardar_datos(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

#Crear estudiante
@app.post("/estudiantes/")
def agregar_estudiante(e: Estudiante):
    data = cargar_datos()
    if any(x["email"] == e.email for x in data):
        raise HTTPException(status_code=400, detail="El estudiante ya existe (email duplicado)")
    if data: # si hay datos previos
        nuevo_id = max(est["id"] for est in data) + 1
    else:
        nuevo_id = 1
    nuevo_estudiante = e.model_dump()
    nuevo_estudiante["id"] = nuevo_id
    data.append(nuevo_estudiante)
    guardar_datos(data)
    return {"mensaje": "Estudiante agregado correctamente"}


