# Python · PY5 · APIs web con FastAPI
#
# EXPLICADO FÁCIL:
# Una API es un mostrador de servicio para otros programas: ellos piden por una
# dirección y tú respondes con datos. FastAPI es una de las formas más modernas y
# rápidas de construirlo en Python.
#
# FÓRMULAS / SINTAXIS:
#   @app.get("/ruta")
#   BaseModel (Pydantic)
#   uvicorn
#   códigos 200/201/400/404/422
#   JWT
#   /docs

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Producto(BaseModel):
    nombre: str
    precio: float

bd: dict[int, Producto] = {}

@app.post("/productos/{id}", status_code=201)
def crear(id: int, p: Producto):
    bd[id] = p
    return p

@app.get("/productos/{id}")
def leer(id: int):
    if id not in bd:
        raise HTTPException(status_code=404, detail="No existe")
    return bd[id]

# --- RESULTADO ESPERADO ---
# Al ejecutar: uvicorn app:app --reload
# POST /productos/1 con {"nombre":"Laptop","precio":800} → 201
# GET /productos/1 → {"nombre":"Laptop","precio":800.0}
# GET /productos/9 → 404 {"detail":"No existe"}
# Documentación automática en http://localhost:8000/docs
