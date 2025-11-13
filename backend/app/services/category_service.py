from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from fastapi import status, HTTPException

from ..repositories.category_rep import CategoryRepository
from ..schemas.category import CategoryResponse, CategoryCreate


class CategoryService:
    def __init__(self, db: AsyncSession):  # 👈 AsyncSession вместо Session
        self.repository = CategoryRepository(db)

    async def get_all_categories(self) -> List[CategoryResponse]:  # 👈 Добавил async
        """Получить все категории"""
        categories = await self.repository.get_all()  # 👈 Добавил await
        return [CategoryResponse.model_validate(cat) for cat in categories]

    async def get_category_by_id(self, category_id: int) -> CategoryResponse:  # 👈 Исправил тип возврата
        """Получить категорию по ID"""
        category = await self.repository.get_by_id(category_id)  # 👈 Добавил await
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Категория с ID {category_id} не найдена."
            )
        return CategoryResponse.model_validate(category)

    async def get_category_by_slug(self, slug: str) -> CategoryResponse:
        """Получить категорию по SLUG"""
        category = await self.repository.get_by_slug(slug)  # 👈 Добавил await
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Категория с SLUG '{slug}' не найдена."
            )
        return CategoryResponse.model_validate(category)

    async def create_category(self, category_data: CategoryCreate) -> CategoryResponse:
        """Создать новую категорию"""
        # Проверяем нет ли категории с таким slug
        existing_category = await self.repository.get_by_slug(category_data.slug) 
        if existing_category:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Категория с SLUG '{category_data.slug}' уже существует."
            )
        
        category = await self.repository.create(category_data)  
        return CategoryResponse.model_validate(category)

    async def update_category(self, category_id: int, category_data: dict) -> CategoryResponse:
        """Обновить категорию"""
        category = await self.repository.update(category_id, category_data)  
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Категория с ID {category_id} не найдена."
            )
        return CategoryResponse.model_validate(category)

    async def delete_category(self, category_id: int) -> bool:
        """Удалить категорию"""
        success = await self.repository.delete(category_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Категория с ID {category_id} не найдена."
            )
        return True

    async def get_category_with_products(self, category_id: int) -> CategoryResponse:
        """Получить категорию с продуктами"""
        category = await self.repository.get_with_products(category_id)  
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Категория с ID {category_id} не найдена."
            )
        return CategoryResponse.model_validate(category)