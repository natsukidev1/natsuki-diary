from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models.usuario import UsuarioInput, UsuarioOutput, LoginInput, TokenOutput
from database_sqlalchemy import get_db
from repositories.usuario_repository import UsuarioRepository
from services.usuario_service import UsuarioService
from services.auth_service import AuthService
from exceptions import UsuarioYaExisteError, CredencialesInvalidasError

router = APIRouter()

@router.post("/registro", response_model=UsuarioOutput, status_code=201)
def registrar_usuario(datos: UsuarioInput, db: Session = Depends(get_db)):
    repo = UsuarioRepository(db)
    auth = AuthService()
    service = UsuarioService(repo, auth)
    
    try:
        nuevo_usuario = service.registrar(datos.username, datos.password)
    except UsuarioYaExisteError as error:
        raise HTTPException(status_code=400, detail=str(error))
    
    return nuevo_usuario

@router.post("/login", response_model=TokenOutput)
def login(datos: LoginInput, db: Session = Depends(get_db)):
    repo = UsuarioRepository(db)
    auth = AuthService()
    service = UsuarioService(repo, auth)
    
    try:
        resultado = service.login(datos.username, datos.password)
    except CredencialesInvalidasError as error:
        raise HTTPException(status_code=401, detail=str(error))
    
    return resultado