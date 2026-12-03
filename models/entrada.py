from pydantic import BaseModel, Field
from datetime import datetime
from typing import List
from .estado import EstadoOutput

class EntradaInput(BaseModel):
    titulo: str = Field(min_length=2, max_length=100)
    contenido: str = Field(min_length=1)
    estados_ids: List[int] = [] # Lista opcional de IDs de estados

class EntradaOutput(BaseModel):
    id: int
    titulo: str
    contenido: str
    fecha: datetime
    usuario_id: int
    estados: List[EstadoOutput] = [] # Para devolver los estados completos