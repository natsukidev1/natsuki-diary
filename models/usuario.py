from pydantic import BaseModel, Field
from datetime import datetime

class UsuarioInput(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=8, max_length=72)

class UsuarioOutput(BaseModel):
    id: int
    username: str
    creado_en: datetime

class LoginInput(BaseModel):
    username: str
    password: str

class TokenOutput(BaseModel):
    access_token: str
    token_type: str