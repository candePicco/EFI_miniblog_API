from typing import Optional, List
from models import Comment
from repositories.comment_repository import CommentRepository
from datetime import datetime

class CommentService:
    def __init__(self):
        self.repo = CommentRepository()

  
    def serialize(self, comment: Comment) -> dict:
        
        created_value = comment.created_at
        if isinstance(created_value, datetime):
            created_value = created_value.isoformat()

        return {
            "id": comment.id,
            "text": comment.text,
            "rating": getattr(comment, "rating", None),
            "created_at": created_value,
            "author_id": comment.user_id,
            "author": {
                "id": comment.author.id,
                "username": comment.author.username
            } if comment.author else None,
            "post_id": comment.post_id
        }

    def list_comments_for_post(self, post_id: int) -> List[dict]:
        comments = self.repo.get_for_post(post_id)
        return [self.serialize(c) for c in comments]

   
    def get_comment(self, comment_id: int) -> Optional[dict]:
        obj = self.repo.get_by_id(comment_id)
        return self.serialize(obj) if obj else None

   
    def create_comment(self, text: str, user_id: int, post_id: int, rating=None) -> dict:
        comment = Comment(text=text, user_id=user_id, post_id=post_id)

        if hasattr(comment, "rating") and rating is not None:
            comment.rating = rating

        self.repo.save(comment)
        return self.serialize(comment)

   
    def update_comment(self, comment_id: int, new_text: str) -> dict:
        comment = self.repo.get_by_id(comment_id)
        comment.text = new_text
        self.repo.save(comment)
        return self.serialize(comment)

    
    def delete_comment(self, comment_id: int):
        comment = self.repo.get_by_id(comment_id)
        self.repo.delete(comment)
