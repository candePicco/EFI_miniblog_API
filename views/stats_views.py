from datetime import datetime, timedelta
from flask import Blueprint, jsonify
from flask.views import MethodView
from flask_jwt_extended import jwt_required, get_jwt

from models import User, Post, Comment
from decorators.roles_decorator import roles_required

# Blueprint con prefijo /api/stats
stats_bp = Blueprint("stats", __name__, url_prefix="/api/stats")


class StatsAPI(MethodView):
    """Devuelve estadísticas del sistema (moderador y admin)."""

    @jwt_required()
    @roles_required("moderator", "admin")
    def get(self):
        # Datos base (visibles para moderator y admin)
        total_posts = Post.query.count()
        total_comments = Comment.query.count()
        total_users = User.query.count()

        data = {
            "total_posts": total_posts,
            "total_comments": total_comments,
            "total_users": total_users,
        }

        # Si el usuario es admin, agrega datos adicionales
        claims = get_jwt()
        if claims.get("role") == "admin":
            last_week = datetime.utcnow() - timedelta(days=7)
            posts_last_week = Post.query.filter(Post.created_at >= last_week).count()
            data["posts_last_week"] = posts_last_week

        return jsonify(data), 200


# Registrar vista
stats_view = StatsAPI.as_view("stats_api")
stats_bp.add_url_rule("/", view_func=stats_view, methods=["GET"])

