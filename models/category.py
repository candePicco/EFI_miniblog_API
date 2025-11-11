from . import db
from .post import post_category

class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)

    posts = db.relationship("Post", secondary=post_category, back_populates="categories")

    def __repr__(self):
        return f"<Category {self.name}>"
