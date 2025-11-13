from flask import Blueprint, request, jsonify
from flask.views import MethodView
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from marshmallow import ValidationError

from services.post_service import PostService
from services.user_service import UserService
from schemas import PostSchema
from decorators.roles_decorator import ownership_or_roles

post_bp = Blueprint("posts", __name__)
post_service = PostService()
user_service = UserService()
post_schema = PostSchema()
posts_schema = PostSchema(many=True)

class PostListAPI(MethodView):
    def get(self):
        posts = post_service.list_public_posts()
        return jsonify(posts_schema.dump(posts)), 200

    @jwt_required()
    def post(self):
        data = request.json or {}
        title = data.get("title")
        content = data.get("content")
        category_ids = data.get("category_ids", [])

        if not title or not content:
            return jsonify({"error": "title y content son obligatorios"}), 400

        user_id = get_jwt_identity()
        post = post_service.create_post(title, content, user_id, category_ids)
        return jsonify(post_schema.dump(post)), 201

class PostDetailAPI(MethodView):
    def get(self, post_id):
        post = post_service.get_post(post_id)
        if not post or not post.is_published:
            return jsonify({"error": "Post no encontrado"}), 404
        return jsonify(post_schema.dump(post)), 200

    @jwt_required()
    def put(self, post_id):
        post = post_service.get_post(post_id)
        if not post:
            return jsonify({"error": "Post no encontrado"}), 404

        claims = get_jwt()
        user_id = int(get_jwt_identity())
        role = claims.get("role")

        if post.user_id != user_id and role != "admin":
            return jsonify({"error": "Solo el autor o admin pueden editar"}), 403

        data = request.json or {}
        title = data.get("title", post.title)
        content = data.get("content", post.content)
        category_ids = data.get("category_ids")

        post = post_service.update_post(post, title, content, category_ids)
        return jsonify(post_schema.dump(post)), 200

    @jwt_required()
    def delete(self, post_id):
        post = post_service.get_post(post_id)
        if not post:
            return jsonify({"error": "Post no encontrado"}), 404

        claims = get_jwt()
        user_id =int(get_jwt_identity())
        role = claims.get("role")

        if post.user_id != user_id and role != "admin":
            return jsonify({"error": "Solo el autor o admin pueden eliminar"}), 403

        post_service.delete_post(post)
        return jsonify({"message": "Post eliminado"}), 200

post_list_view = PostListAPI.as_view("posts_list")
post_detail_view = PostDetailAPI.as_view("posts_detail")

post_bp.add_url_rule("/posts", view_func=post_list_view, methods=["GET", "POST"])
post_bp.add_url_rule("/posts/<int:post_id>", view_func=post_detail_view, methods=["GET", "PUT", "DELETE"])
