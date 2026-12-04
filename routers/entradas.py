from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models.entrada import EntradaInput, EntradaOutput
from database_sqlalchemy import get_db
from repositories.entrada_repository import EntradaRepository
from services.entrada_service import EntradaService
from auth import verificar_token
from typing import List

router = APIRouter()

@router.get("", response_model=List[EntradaOutput])
def listar_entradas(
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = EntradaRepository(db)
    service = EntradaService(repo)
    return service.listar(usuario["user_id"])

@router.post("", response_model=EntradaOutput, status_code=201)
def crear_entrada(
    datos: EntradaInput,
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = EntradaRepository(db)
    service = EntradaService(repo)
    return service.crear(datos, usuario["user_id"])

@router.get("/{entrada_id}", response_model=EntradaOutput)
def obtener_entrada(
    entrada_id: int,
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = EntradaRepository(db)
    service = EntradaService(repo)
    
    entrada = service.obtener(entrada_id, usuario["user_id"])
    if not entrada:
        raise HTTPException(status_code=404, detail="Entrada no encontrada")
    return entrada

@router.delete("/{entrada_id}", status_code=204)
def borrar_entrada(
    entrada_id: int,
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = EntradaRepository(db)
    service = EntradaService(repo)
    
    if not service.borrar(entrada_id, usuario["user_id"]):
        raise HTTPException(status_code=404, detail="Entrada no encontrada")
    return None