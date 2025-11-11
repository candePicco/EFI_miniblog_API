from . import db
from werkzeug.security import generate_password_hash, check_password_hash

class UserCredentials(db.Model):
    __tablename__ = "user_credentials"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, unique=True)
    password_hash = db.Column(db.String(256), nullable=False)

   
    role = db.Column(db.String(20), default="user", nullable=False)

    user = db.relationship("User", back_populates="credentials")

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)
