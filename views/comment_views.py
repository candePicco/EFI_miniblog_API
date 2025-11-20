from flask import Blueprint, request, jsonify
from flask.views import MethodView
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from services.comment_service import CommentService
from services.post_service import PostService

comment_bp = Blueprint("comments", __name__)
comment_service = CommentService()
post_service = PostService()


class PostCommentsAPI(MethodView):

    def get(self, post_id):
        post = post_service.get_post(post_id)
        if not post:
            return jsonify({"error": "Post no encontrado"}), 404

        comments = comment_service.list_comments_for_post(post_id)
        return jsonify(comments), 200   

    @jwt_required()
    def post(self, post_id):
        post = post_service.get_post(post_id)
        if not post:
            return jsonify({"error": "Post no encontrado"}), 404

        data = request.json or {}
        text = data.get("text")
        rating = data.get("rating")

        if not text:
            return jsonify({"error": "text es obligatorio"}), 400

        user_id = int(get_jwt_identity())

        try:
            comment = comment_service.create_comment(text, user_id, post_id, rating)
            return jsonify(comment), 201   
        except Exception as e:
            print("❌ Error creando comentario:", e)
            return jsonify({"error": "Error al crear comentario"}), 500




class CommentDetailAPI(MethodView):

    @jwt_required()
    def put(self, comment_id):
        comment = comment_service.get_comment(comment_id)
        if not comment:
            return jsonify({"error": "Comentario no encontrado"}), 404

        claims = get_jwt()
        role = (claims.get("role") or "").lower()
        user_id = int(get_jwt_identity())

        if comment["author_id"] != user_id and role not in ("moderator", "admin"):
            return jsonify({"error": "No tenés permisos para editar este comentario"}), 403

        data = request.json or {}
        new_text = data.get("text")

        if not new_text:
            return jsonify({"error": "text es obligatorio"}), 400

        updated = comment_service.update_comment(comment["id"], new_text)
        return jsonify(updated), 200

    @jwt_required()
    def delete(self, comment_id):
        comment = comment_service.get_comment(comment_id)
        if not comment:
            return jsonify({"error": "Comentario no encontrado"}), 404

        claims = get_jwt()
        role = (claims.get("role") or "").lower()
        user_id = int(get_jwt_identity())

        if comment["author_id"] != user_id and role not in ("moderator", "admin"):
            return jsonify({"error": "No tenés permisos para eliminar este comentario"}), 403

        comment_service.delete_comment(comment_id)
        return jsonify({"message": "Comentario eliminado"}), 200




post_comments_view = PostCommentsAPI.as_view("post_comments")
comment_detail_view = CommentDetailAPI.as_view("comment_detail")

comment_bp.add_url_rule("/posts/<int:post_id>/comments",
                        view_func=post_comments_view,
                        methods=["GET", "POST"])

comment_bp.add_url_rule("/comments/<int:comment_id>",
                        view_func=comment_detail_view,
                        methods=["PUT", "DELETE"])

