from flask import Blueprint, jsonify, request
from flask.views import MethodView
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity

from services.user_service import UserService
from schemas import UserSchema
from decorators.roles_decorator import roles_required


user_bp = Blueprint("users", __name__, url_prefix="/api/users")


user_service = UserService()
user_schema = UserSchema()
users_schema = UserSchema(many=True)


class UserListAPI(MethodView):
    """Lista todos los usuarios del sistema (solo admin)."""
    @jwt_required()
    @roles_required("admin")
    def get(self):
        users = user_service.list_users()
        if not users:
            return jsonify({"message": "No hay usuarios registrados"}), 200
        return jsonify(users_schema.dump(users)), 200



class UserDetailAPI(MethodView):
    """Permite ver o desactivar un usuario."""
    @jwt_required()
    def get(self, user_id):
        claims = get_jwt()
        current_user_id = get_jwt_identity()
        role = claims.get("role")

       
        if current_user_id != user_id and role != "admin":
            return jsonify({"error": "Solo el propio usuario o un administrador pueden ver este recurso"}), 403

        user = user_service.get_user_by_id(user_id)
        if not user:
            return jsonify({"error": "Usuario no encontrado"}), 404

        return jsonify(user_schema.dump(user)), 200

    @jwt_required()
    @roles_required("admin")
    def delete(self, user_id):
        """Desactiva un usuario (soft delete)."""
        ok, msg = user_service.deactivate_user(user_id)
        status = 200 if ok else 404
        return jsonify({"message": msg}), status



class UserRoleAPI(MethodView):
    """Permite al admin cambiar el rol de un usuario."""
    @jwt_required()
    @roles_required("admin")
    def patch(self, user_id):
        data = request.get_json() or {}
        new_role = data.get("role")

        if new_role not in ("user", "moderator", "admin"):
            return jsonify({"error": "Rol inválido. Usa: user, moderator o admin."}), 400

        ok, msg = user_service.change_role(user_id, new_role)
        status = 200 if ok else 404
        return jsonify({"message": msg}), status


user_list_view = UserListAPI.as_view("users_list")
user_detail_view = UserDetailAPI.as_view("users_detail")
user_role_view = UserRoleAPI.as_view("users_role")


user_bp.add_url_rule("/", view_func=user_list_view, methods=["GET"])

user_bp.add_url_rule("/<int:user_id>", view_func=user_detail_view, methods=["GET", "DELETE"])

user_bp.add_url_rule("/<int:user_id>/role", view_func=user_role_view, methods=["PATCH"])
