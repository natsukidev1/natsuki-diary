from repositories.entrada_repository import EntradaRepository

class EntradaService:
    def __init__(self, repositorio: EntradaRepository):
        self.repo = repositorio

    def crear(self, datos, usuario_id: int):
        """Crea una entrada usando los datos del modelo Pydantic y los estados."""
        return self.repo.crear(
            titulo=datos.titulo,
            contenido=datos.contenido,
            usuario_id=usuario_id,
            estados_ids=datos.estados_ids
        )

    def listar(self, usuario_id: int):
        """Devuelve todas las entradas del usuario."""
        return self.repo.listar_por_usuario(usuario_id)

    def obtener(self, entrada_id: int, usuario_id: int):
        """Busca una entrada y devuelve None si no existe o no es del usuario."""
        return self.repo.obtener_por_id_y_usuario(entrada_id, usuario_id)

    def borrar(self, entrada_id: int, usuario_id: int):
        """Borra una entrada si pertenece al usuario."""
        entrada = self.repo.obtener_por_id_y_usuario(entrada_id, usuario_id)
        if not entrada:
            return False
        
        self.repo.borrar(entrada)
        return True