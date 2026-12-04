from sqlalchemy.orm import Session
from models_sqlalchemy import Usuario

class UsuarioRepository:
    def __init__(self, db: Session):
        self.db = db

    def crear(self, username: str, password_hash: str):
        """Crea un nuevo usuario en la base de datos."""
        nuevo = Usuario(username=username, password_hash=password_hash)
        self.db.add(nuevo)
        self.db.commit()
        self.db.refresh(nuevo)
        return nuevo

    def obtener_por_username(self, username: str):
        """Busca un usuario por su username. Devuelve None si no existe."""
        return self.db.query(Usuario).filter(Usuario.username == username).first()