from flask_marshmallow import Marshmallow
from models import User, Post, Comment, Category

ma = Marshmallow()

# ======================
#   USER SCHEMA
# ======================
class UserSchema(ma.SQLAlchemySchema):
    class Meta:
        model = User
        load_instance = True
        ordered = True

    id = ma.auto_field()
    username = ma.auto_field()
    email = ma.auto_field()
    role = ma.auto_field()
    is_active = ma.auto_field()
    created_at = ma.auto_field()


# ======================
#   AUTH SCHEMAS
# ======================
class RegisterSchema(ma.Schema):
    class Meta:
        ordered = True

    username = ma.String(required=True)
    email = ma.Email(required=True)
    password = ma.String(required=True, load_only=True)


class LoginSchema(ma.Schema):
    class Meta:
        ordered = True

    email = ma.Email(required=True)
    password = ma.String(required=True, load_only=True)


# ======================
#   CATEGORY SCHEMA
# ======================
class CategorySchema(ma.SQLAlchemySchema):
    class Meta:
        model = Category
        load_instance = True
        ordered = True

    id = ma.auto_field()
    name = ma.auto_field()


# ======================
#   POST SCHEMA
# ======================
class PostSchema(ma.SQLAlchemySchema):
    class Meta:
        model = Post
        load_instance = True
        ordered = True

    id = ma.auto_field()
    title = ma.auto_field()
    content = ma.auto_field()
    created_at = ma.auto_field()
    updated_at = ma.auto_field()
    is_published = ma.auto_field()
    user_id = ma.auto_field()

    categories = ma.Nested(CategorySchema, many=True)

    # Autor del post
    author = ma.Nested(UserSchema, only=("id", "username", "email"), attribute="author")


# ======================
#   COMMENT SCHEMA (🔥 FIX IMPORTANTE)
# ======================
class CommentSchema(ma.SQLAlchemySchema):
    class Meta:
        model = Comment
        load_instance = True
        ordered = True

    id = ma.auto_field()
    text = ma.auto_field()
    created_at = ma.auto_field()
    is_visible = ma.auto_field()

    # 🔥 DATOS QUE NECESITA EL FRONTEND
    user_id = ma.auto_field()
    post_id = ma.auto_field()

    # 🔥 Enviamos también el autor (para mostrar username)
    author = ma.Nested(UserSchema, only=("id", "username"), attribute="author")
