from typing import Optional, List
from models import db, Comment

class CommentRepository:
    @staticmethod
    def get_for_post(post_id: int) -> list[Comment]:
        return Comment.query.filter_by(post_id=post_id, is_visible=True).order_by(Comment.created_at.desc()).all()

    @staticmethod
    def get_by_id(comment_id: int) -> Optional[Comment]:
        return Comment.query.get(comment_id)

    @staticmethod
    def save(comment: Comment):
        db.session.add(comment)
        db.session.commit()

    @staticmethod
    def delete(comment: Comment):
        db.session.delete(comment)
        db.session.commit()
