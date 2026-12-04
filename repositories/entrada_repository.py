from sqlalchemy.orm import Session
from models_sqlalchemy import Entrada, Estado
from typing import List

class EntradaRepository:
    def __init__(self, db: Session):
        self.db = db

    def crear(self, titulo: str, contenido: str, usuario_id: int, estados_ids: List[int]):
        """Crea una nueva entrada en el diario y le asocia los estados seleccionados."""
        nueva = Entrada(
            titulo=titulo,
            contenido=contenido,
            usuario_id=usuario_id
        )
        self.db.add(nueva)
        self.db.commit()
        self.db.refresh(nueva)

        # Si se seleccionaron estados, los asociamos
        if estados_ids:
            estados = self.db.query(Estado).filter(Estado.id.in_(estados_ids)).all()
            nueva.estados = estados
            self.db.commit()
            self.db.refresh(nueva)

        return nueva

    def listar_por_usuario(self, usuario_id: int):
        """Devuelve todas las entradas del usuario ordenadas por fecha descendente."""
        return self.db.query(Entrada).filter(Entrada.usuario_id == usuario_id).order_by(Entrada.fecha.desc()).all()

    def obtener_por_id_y_usuario(self, entrada_id: int, usuario_id: int):
        """Busca una entrada por su ID, pero solo si pertenece al usuario."""
        return self.db.query(Entrada).filter(Entrada.id == entrada_id, Entrada.usuario_id == usuario_id).first()

    def borrar(self, entrada):
        """Borra una entrada de la base de datos."""
        self.db.delete(entrada)
        self.db.commit()