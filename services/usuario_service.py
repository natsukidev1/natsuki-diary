import bcrypt
from repositories.usuario_repository import UsuarioRepository
from services.auth_service import AuthService
from exceptions import UsuarioYaExisteError, CredencialesInvalidasError

class UsuarioService:
    def __init__(self, repositorio: UsuarioRepository, auth_service: AuthService):
        self.repo = repositorio
        self.auth_service = auth_service

    def registrar(self, username: str, password: str):
        existente = self.repo.obtener_por_username(username)
        if existente:
            raise UsuarioYaExisteError("El nombre de usuario ya está en uso")

        password_bytes = password.encode("utf-8")
        hash_bytes = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        hash_str = hash_bytes.decode("utf-8")

        return self.repo.crear(username, hash_str)

    def verificar_credenciales(self, username: str, password: str):
        usuario = self.repo.obtener_por_username(username)
        if not usuario:
            return None

        password_bytes = password.encode("utf-8")
        hash_bytes = usuario.password_hash.encode("utf-8")

        if not bcrypt.checkpw(password_bytes, hash_bytes):
            return None
        return usuario

    def login(self, username: str, password: str):
        usuario = self.verificar_credenciales(username, password)
        if not usuario:
            raise CredencialesInvalidasError("Credenciales inválidas")
        return self.auth_service.generar_token(usuario)