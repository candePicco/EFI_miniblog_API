from typing import Optional
from models import Comment
from repositories.comment_repository import CommentRepository

class CommentService:
    def __init__(self):
        self.repo = CommentRepository()

    def list_comments_for_post(self, post_id: int):
        return self.repo.get_for_post(post_id)

    def get_comment(self, comment_id: int) -> Optional[Comment]:
        return self.repo.get_by_id(comment_id)

    def create_comment(self, text: str, user_id: int, post_id: int) -> Comment:
        comment = Comment(text=text, user_id=user_id, post_id=post_id)
        self.repo.save(comment)
        return comment

    def delete_comment(self, comment: Comment):
        self.repo.delete(comment)
