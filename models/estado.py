from pydantic import BaseModel, Field

class EstadoInput(BaseModel):
    nombre: str = Field(min_length=2, max_length=50)
    color: str = Field(pattern=r"^#[0-9a-fA-F]{6}$") # Valida que sea un color hexadecimal

class EstadoOutput(BaseModel):
    id: int
    nombre: str
    color: str
    usuario_id: int