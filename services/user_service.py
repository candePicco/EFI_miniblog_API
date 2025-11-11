from typing import Tuple, Optional
from models import User, UserCredentials
from repositories.user_repository import UserRepository

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def register_user(self, username: str, email: str, password: str) -> Tuple[bool, str, Optional[User]]:
        existing = self.repo.get_by_email(email)
        if existing:
            return False, "El email ya está registrado", None

        user = User(username=username, email=email)
        credentials = UserCredentials(user=user, role="user")
        credentials.set_password(password)

        self.repo.save(user, credentials)
        return True, "Usuario creado correctamente", user

    def get_user_by_email(self, email: str) -> Optional[User]:
        return self.repo.get_by_email(email)

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        return self.repo.get_by_id(user_id)

    def list_users(self):
        return self.repo.get_all()

    def change_role(self, user_id: int, new_role: str) -> Tuple[bool, str]:
        user = self.repo.get_by_id(user_id)
        if not user:
            return False, "Usuario no encontrado"
        self.repo.change_role(user, new_role)
        return True, "Rol actualizado"

    def deactivate_user(self, user_id: int) -> Tuple[bool, str]:
        user = self.repo.get_by_id(user_id)
        if not user:
            return False, "Usuario no encontrado"
        self.repo.deactivate(user)
        return True, "Usuario desactivado"
