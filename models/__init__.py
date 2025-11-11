from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User
from .user_credentials import UserCredentials
from .post import Post
from .comment import Comment
from .category import Category
