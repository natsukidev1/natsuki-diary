from sqlalchemy.orm import Session
from models_sqlalchemy import Estado

class EstadoRepository:
    def __init__(self, db: Session):
        self.db = db

    def crear(self, nombre: str, color: str, usuario_id: int):
        """Crea un nuevo estado de ánimo para el usuario."""
        nuevo = Estado(nombre=nombre, color=color, usuario_id=usuario_id)
        self.db.add(nuevo)
        self.db.commit()
        self.db.refresh(nuevo)
        return nuevo

    def listar_por_usuario(self, usuario_id: int):
        """Devuelve todos los estados del usuario."""
        return self.db.query(Estado).filter(Estado.usuario_id == usuario_id).all()

    def obtener_por_id_y_usuario(self, estado_id: int, usuario_id: int):
        """Busca un estado por su ID, pero solo si pertenece al usuario."""
        return self.db.query(Estado).filter(Estado.id == estado_id, Estado.usuario_id == usuario_id).first()

    def borrar(self, estado):
        """Borra un estado de la base de datos."""
        self.db.delete(estado)
        self.db.commit()