from typing import Optional
from models import Category
from repositories.category_repository import CategoryRepository

class CategoryService:
    def __init__(self):
        self.repo = CategoryRepository()

    def list_categories(self):
        return self.repo.get_all()

    def get_category(self, category_id: int) -> Optional[Category]:
        return self.repo.get_by_id(category_id)

    def create_category(self, name: str) -> Category:
        category = Category(name=name)
        self.repo.save(category)
        return category

    def update_category(self, category: Category, name: str) -> Category:
        category.name = name
        self.repo.save(category)
        return category

    def delete_category(self, category: Category):
        self.repo.delete(category)
