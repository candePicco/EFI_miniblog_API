from flask import Blueprint, request, jsonify
from flask.views import MethodView
from flask_jwt_extended import jwt_required
from marshmallow import ValidationError

from services.category_service import CategoryService
from schemas import CategorySchema
from decorators.roles_decorator import roles_required

category_bp = Blueprint("categories", __name__)
category_service = CategoryService()
category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)

class CategoryListAPI(MethodView):
    def get(self):
        categories = category_service.list_categories()
        return jsonify(categories_schema.dump(categories)), 200

    @jwt_required()
    @roles_required("moderator", "admin")
    def post(self):
        data = request.json or {}
        name = data.get("name")
        if not name:
            return jsonify({"error": "name es obligatorio"}), 400
        category = category_service.create_category(name)
        return jsonify(category_schema.dump(category)), 201

class CategoryDetailAPI(MethodView):
    def get(self, category_id):
        category = category_service.get_category(category_id)
        if not category:
            return jsonify({"error": "Categoría no encontrada"}), 404
        return jsonify(category_schema.dump(category)), 200

    @jwt_required()
    @roles_required("moderator", "admin")
    def put(self, category_id):
        category = category_service.get_category(category_id)
        if not category:
            return jsonify({"error": "Categoría no encontrada"}), 404

        data = request.json or {}
        name = data.get("name")
        if not name:
            return jsonify({"error": "name es obligatorio"}), 400

        category = category_service.update_category(category, name)
        return jsonify(category_schema.dump(category)), 200

    @jwt_required()
    @roles_required("admin")
    def delete(self, category_id):
        category = category_service.get_category(category_id)
        if not category:
            return jsonify({"error": "Categoría no encontrada"}), 404
        category_service.delete_category(category)
        return jsonify({"message": "Categoría eliminada"}), 200

category_list_view = CategoryListAPI.as_view("categories_list")
category_detail_view = CategoryDetailAPI.as_view("categories_detail")

category_bp.add_url_rule("/categories", view_func=category_list_view, methods=["GET", "POST"])
category_bp.add_url_rule("/categories/<int:category_id>", view_func=category_detail_view, methods=["GET", "PUT", "DELETE"])
