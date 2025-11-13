from datetime import timedelta
import os
from flask import Flask, jsonify
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_marshmallow import Marshmallow
from models import db
from flask_cors import CORS 

# Importar Blueprints
from views.auth_views import auth_bp
from views.post_views import post_bp
from views.comment_views import comment_bp
from views.category_views import category_bp
from views.user_views import user_bp
from views.stats_views import stats_bp

def create_app():
    app = Flask(__name__)

    # =========================
    # ⚙️ CONFIGURACIÓN BÁSICA
    # =========================
    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@localhost/EFI_miniBlog_api"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "clave_super_secreta")
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "jwt_super_secreto")
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=24)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    # ==============
    # 🔌 EXTENSIONES
    # ==============
    db.init_app(app)
    Migrate(app, db)
    JWTManager(app)
    Marshmallow(app)

    # =====================
    # 📦 BLUEPRINTS (vistas modulares)
    # =====================
    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(post_bp, url_prefix="/api")
    app.register_blueprint(comment_bp, url_prefix="/api")
    app.register_blueprint(category_bp, url_prefix="/api")
    app.register_blueprint(user_bp)   # ya tiene url_prefix="/api/users"
    app.register_blueprint(stats_bp)  # ya tiene url_prefix="/api/stats"

    # ==============================
    # ⚠️ MANEJO DE ERRORES COMUNES
    # ==============================
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Recurso no encontrado"}), 404

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"error": "Solicitud inválida"}), 400

    # =============================
    # 🏠 RUTA PRINCIPAL (root)
    # =============================
    @app.get("/")
    def root():
        return jsonify({
            "message": "API EFI MiniBlog - Programación Python I",
            "status": "OK",
            "endpoints": [
                "/api/register",
                "/api/login",
                "/api/posts",
                "/api/comments",
                "/api/categories",
                "/api/users",
                "/api/stats"
            ]
        })

    return app



if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()   # crea las tablas si no existen
        seed_data(app)    # inserta datos iniciales si la base está vacía
    app.run(debug=True)
