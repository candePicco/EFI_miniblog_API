from typing import Optional, List
from models import db, Post

class PostRepository:
    @staticmethod
    def get_all_published() -> list[Post]:
        return Post.query.filter_by(is_published=True).order_by(Post.created_at.desc()).all()

    @staticmethod
    def get_by_id(post_id: int) -> Optional[Post]:
        return Post.query.get(post_id)

    @staticmethod
    def save(post: Post):
        db.session.add(post)
        db.session.commit()

    @staticmethod
    def delete(post: Post):
        db.session.delete(post)
        db.session.commit()
