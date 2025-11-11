from sqlalchemy.orm import Session
from typing import List, Optional
from ..repositories.category_rep import CategoryRepository
from ..schemas.category import CategoryResponse, CategoryCreate
from fastapi import status, HTTPException


class CategoryService:
    def __inti__(self, db: Session):
        self.repository = CategoryRepository(db)

    def get_all_categories(self) -> List[CategoryResponse]:

        categories = self.repository.get_all()
        return [CategoryResponse.model_validate(cat) for cat in categories]

    def get_category_by_id(self, category_id: int) -> CategoryRepository:

        category = self.repository.get_by_id(category_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail=f"Категория с ID {category_id} не найдена.")
        return CategoryResponse.model_validate(category)

    def create_category(self, category_data: CategoryCreate) -> CategoryResponse:

        category = self.repository.create(category_data)
        return CategoryResponse.model_validate(category)
