from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from marshmallow import ValidationError

from services.user_service import UserService
from schemas import RegisterSchema, LoginSchema, UserSchema

auth_bp = Blueprint("auth", __name__)

user_service = UserService()
register_schema = RegisterSchema()
login_schema = LoginSchema()
user_schema = UserSchema()

@auth_bp.post("/register")
def register():
    try:
        data = register_schema.load(request.json or {})
    except ValidationError as err:
        return jsonify(err.messages), 400

    ok, msg, user = user_service.register_user(
        username=data["username"],
        email=data["email"],
        password=data["password"],
    )
    if not ok:
        return jsonify({"error": msg}), 400

    return jsonify({
        "message": msg,
        "user": user_schema.dump(user)
    }), 201

@auth_bp.post("/login")
def login():
    try:
        data = login_schema.load(request.json or {})
    except ValidationError as err:
        return jsonify(err.messages), 400

    user = user_service.get_user_by_email(data["email"])
    if not user or not user.credentials or not user.credentials.check_password(data["password"]):
        return jsonify({"error": "Credenciales inválidas"}), 401

    additional_claims = {
        "email": user.email,
        "role": user.role,
    }

    # 👉 IMPORTANTE: identity debe ser el ID en entero
    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={"role": user.role}
    )

    return jsonify({"access_token": access_token}), 200