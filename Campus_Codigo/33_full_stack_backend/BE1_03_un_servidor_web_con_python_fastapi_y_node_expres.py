# Full Stack: Backend · BE1 · Un servidor web con Python (FastAPI) y Node (Express)
#
# EXPLICADO FÁCIL:
# Un framework web es una cocina equipada: te da los fogones (rutas, validación, JSON)
# para que te concentres en la receta (tu lógica).
#
# FÓRMULAS / SINTAXIS:
#   ruta
#   validación
#   middleware
#   inyección de dependencias
#   CORS
#   configuración por entorno

# FastAPI
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()
class Producto(BaseModel):
    nombre: str
    precio: float
bd = {}
@app.post("/productos", status_code=201)
def crear(p: Producto):
    bd[len(bd)+1] = p
    return {"id": len(bd), **p.model_dump()}
@app.get("/productos/{id}")
def leer(id: int):
    if id not in bd: raise HTTPException(404, "no encontrado")
    return bd[id]
