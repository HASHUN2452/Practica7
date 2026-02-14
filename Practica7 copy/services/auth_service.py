# services/auth_service.py
from dataclasses import dataclass
from enum import Enum

class UserRole(Enum):
    ADMIN = "admin"
    ESTUDIANTE = "estudiante"
    MAESTRO = "maestro"

@dataclass(frozen=True)
class AuthResult:
    ok: bool
    message: str = ""
    role: UserRole = None

class AuthService:
    """
    Servicio de autenticación con sistema de roles.
    """
    def __init__(self):
        # Diccionario de usuarios: {username: (password, role)}
        self._users = {
            "admin": ("1234", UserRole.ADMIN),
            "estudiante": ("1234", UserRole.ESTUDIANTE),
            "maestro": ("1234", UserRole.MAESTRO)
        }

    def login(self, username: str, password: str) -> AuthResult:
        if not username or not password:
            return AuthResult(False, "Usuario y contraseña son requeridos.")
        
        if username in self._users:
            stored_password, role = self._users[username]
            if password == stored_password:
                return AuthResult(True, "Autenticación exitosa.", role)
        
        return AuthResult(False, "Usuario o contraseña incorrectos.")
