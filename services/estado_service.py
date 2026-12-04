from repositories.estado_repository import EstadoRepository

class EstadoService:
    def __init__(self, repositorio: EstadoRepository):
        self.repo = repositorio

    def crear(self, datos, usuario_id: int):
        """Crea un estado usando los datos del modelo Pydantic."""
        return self.repo.crear(
            nombre=datos.nombre,
            color=datos.color,
            usuario_id=usuario_id
        )

    def listar(self, usuario_id: int):
        """Devuelve todos los estados del usuario."""
        return self.repo.listar_por_usuario(usuario_id)

    def borrar(self, estado_id: int, usuario_id: int):
        """Borra un estado si pertenece al usuario."""
        estado = self.repo.obtener_por_id_y_usuario(estado_id, usuario_id)
        if not estado:
            return False
        
        self.repo.borrar(estado)
        return True