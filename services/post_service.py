from typing import Tuple, Optional
from models import Post, Category
from repositories.post_repository import PostRepository
from repositories.category_repository import CategoryRepository

class PostService:
    def __init__(self):
        self.repo = PostRepository()
        self.category_repo = CategoryRepository()

    def list_public_posts(self):
        return self.repo.get_all_published()

    def get_post(self, post_id: int) -> Optional[Post]:
        return self.repo.get_by_id(post_id)

    def create_post(self, title: str, content: str, user_id: int, category_ids=None) -> Post:
        post = Post(title=title, content=content, user_id=user_id)
        if category_ids:
            categories = [self.category_repo.get_by_id(cid) for cid in category_ids]
            post.categories = [c for c in categories if c is not None]
        self.repo.save(post)
        return post

    def update_post(self, post: Post, title: str, content: str, category_ids=None) -> Post:
        post.title = title
        post.content = content
        if category_ids is not None:
            categories = [self.category_repo.get_by_id(cid) for cid in category_ids]
            post.categories = [c for c in categories if c is not None]
        self.repo.save(post)
        return post

    def delete_post(self, post: Post):
        self.repo.delete(post)
