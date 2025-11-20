
from typing import Optional, List
from models import db, Category

class CategoryRepository:
    @staticmethod
    def get_all() -> list[Category]:
        return Category.query.order_by(Category.name.asc()).all()

    @staticmethod
    def get_by_id(category_id: int) -> Optional[Category]:
        return Category.query.get(category_id)

    @staticmethod
    def save(category: Category):
        db.session.add(category)
        db.session.commit()

    @staticmethod
    def delete(category: Category):
        db.session.delete(category)
        db.session.commit()