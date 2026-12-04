from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models.estado import EstadoInput, EstadoOutput
from database_sqlalchemy import get_db
from repositories.estado_repository import EstadoRepository
from services.estado_service import EstadoService
from auth import verificar_token
from typing import List

router = APIRouter()

@router.get("", response_model=List[EstadoOutput])
def listar_estados(
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = EstadoRepository(db)
    service = EstadoService(repo)
    return service.listar(usuario["user_id"])

@router.post("", response_model=EstadoOutput, status_code=201)
def crear_estado(
    datos: EstadoInput,
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = EstadoRepository(db)
    service = EstadoService(repo)
    return service.crear(datos, usuario["user_id"])

@router.delete("/{estado_id}", status_code=204)
def borrar_estado(
    estado_id: int,
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = EstadoRepository(db)
    service = EstadoService(repo)
    
    if not service.borrar(estado_id, usuario["user_id"]):
        raise HTTPException(status_code=404, detail="Estado no encontrado")
    return None