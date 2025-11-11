from typing import Optional
from models import db, User, UserCredentials

class UserRepository:
    @staticmethod
    def get_by_email(email: str) -> Optional[User]:
        return User.query.filter_by(email=email).first()

    @staticmethod
    def get_by_id(user_id: int) -> Optional[User]:
        return User.query.get(user_id)

    @staticmethod
    def get_all():
        return User.query.all()

    @staticmethod
    def save(user: User, credentials: UserCredentials):
        db.session.add(user)
        db.session.add(credentials)
        db.session.commit()

    @staticmethod
    def change_role(user: User, new_role: str):
        user.role = new_role
        if user.credentials:
            user.credentials.role = new_role
        db.session.commit()

    @staticmethod
    def deactivate(user: User):
        user.is_active = False
        db.session.commit()
