from app import create_app, db
from models.user import User
from models.user_credentials import UserCredentials
from models.post import Post
from models.comment import Comment
from models.category import Category
from passlib.hash import bcrypt
from datetime import datetime

app = create_app()  # 👈 esto evita el import circular

with app.app_context():
    print("🔍 Verificando datos existentes...")

    # =============================
    # 👥 Usuarios + Credenciales
    # =============================
    if User.query.count() == 0:
        print("📦 Insertando usuarios iniciales...")
        admin = User(username="Abril", email="abril@gmail.com",
                     role="admin", is_active=True, created_at=datetime.utcnow())
        mod = User(username="Lucia", email="lucia@gmail.com",
                   role="moderator", is_active=True, created_at=datetime.utcnow())
        user = User(username="Cande", email="candepicco@hotmail.com",
                    role="user", is_active=True, created_at=datetime.utcnow())

        db.session.add_all([admin, mod, user])
        db.session.flush()  # obtener IDs

        creds = [
            UserCredentials(user_id=admin.id, password_hash=bcrypt.hash("abril123")),
            UserCredentials(user_id=mod.id, password_hash=bcrypt.hash("lucia123")),
            UserCredentials(user_id=user.id, password_hash=bcrypt.hash("cande123"))
        ]
        db.session.add_all(creds)
        db.session.commit()
        print("✅ Usuarios y credenciales agregados.")
    else:
        print("🟢 Usuarios ya existentes, no se modifican.")

    # =============================
    # 🏷 Categorías
    # =============================
    if Category.query.count() == 0:
        print("📦 Insertando categorías...")
        categories = [
            Category(name="Tecnología"),
            Category(name="Cocina"),
            Category(name="Viajes")
        ]
        db.session.add_all(categories)
        db.session.commit()
        print("✅ Categorías agregadas.")
    else:
        print("🟢 Categorías ya existentes, no se modifican.")

    # =============================
    # 📝 Posts
    # =============================
    if Post.query.count() == 0:
        print("📦 Insertando posts de ejemplo...")
        admin = User.query.filter_by(email="abril@gmail.com").first()
        cat = Category.query.first()

        post = Post(
            title="Bienvenidos al MiniBlog",
            content="Primer post creado automáticamente.",
            created_at=datetime.utcnow(),
            author_id=admin.id,
            category_id=cat.id
        )
        db.session.add(post)
        db.session.commit()
        print("✅ Post inicial agregado.")
    else:
        print("🟢 Posts ya existentes, no se modifican.")

    # =============================
    # 💬 Comentarios
    # =============================
    if Comment.query.count() == 0:
        print("📦 Insertando comentarios...")
        user = User.query.filter_by(email="candepicco@hotmail.com").first()
        post = Post.query.first()

        comment = Comment(
            text="Excelente post! 👏",
            user_id=user.id,
            post_id=post.id
        )
        db.session.add(comment)
        db.session.commit()
        print("✅ Comentario agregado.")
    else:
        print("🟢 Comentarios ya existentes, no se modifican.")

    print("🎉 Base de datos verificada y actualizada.")
