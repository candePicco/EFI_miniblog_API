from functools import wraps
from flask import jsonify
from flask_jwt_extended import get_jwt, get_jwt_identity


def roles_required(*roles):
    
    def wrapper(fn):
        @wraps(fn)
        def decorated(*args, **kwargs):
            try:
                claims = get_jwt()
                role = claims.get("role")

                if not role:
                    return jsonify({"error": "Token inválido o sin rol definido"}), 401

                if role not in roles:
                    return jsonify({"error": "No tenés permisos para esta acción"}), 403

                return fn(*args, **kwargs)

            except Exception:
                return jsonify({"error": "Error al verificar permisos"}), 401

        return decorated
    return wrapper


def ownership_or_roles(get_owner_id, *roles):
   
    def wrapper(fn):
        @wraps(fn)
        def decorated(*args, **kwargs):
            try:
                claims = get_jwt()
                role = claims.get("role")
                current_user_id = get_jwt_identity()
                owner_id = get_owner_id(*args, **kwargs)

               
                if role in roles or current_user_id == owner_id:
                    return fn(*args, **kwargs)

                return jsonify({"error": "No tenés permisos para esta acción"}), 403

            except Exception:
                return jsonify({"error": "Error al verificar propiedad o rol"}), 401

        return decorated
    return wrapper
