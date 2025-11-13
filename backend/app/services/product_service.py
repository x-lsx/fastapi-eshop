from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from fastapi import status, HTTPException

from ..repositories.product_rep import ProductRepository
from ..repositories.category_rep import CategoryRepository
from ..schemas.product import ProductCreate, ProductResponse, ProductListResponse


class ProductService:

    def __init__(self, db: AsyncSession):
        self.product_repository = ProductRepository(db)
        self.category_repository = CategoryRepository(db)

    async def get_all_products(self) -> ProductListResponse:
        """Получить все продукты"""
        products = await self.product_repository.get_all()
        products_response = [
            ProductResponse.model_validate(prod) for prod in products
        ]
        return ProductListResponse(products=products_response, total=len(products_response))

    async def get_product_by_id(self, product_id: int) -> ProductResponse:
        """Получить продукт по ID"""
        product = await self.product_repository.get_by_id(product_id)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Продукт с ID {product_id} не найден."
            )
        return ProductResponse.model_validate(product)

    async def get_products_by_category(self, category_id: int) -> ProductListResponse:
        """Получить продукты по категории"""
        category = await self.category_repository.get_by_id(category_id)
        
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Категория с ID {category_id} не найдена."
            )
            
        products = await self.product_repository.get_by_category(category_id)
        products_response = [ProductResponse.model_validate(prod) for prod in products]
        
        return ProductListResponse(products=products_response, total=len(products_response))

    async def get_products_by_category_slug(self, slug: str):
        category = await self.category_repository.get_by_slug(slug)
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Категория '{slug}' не найдена"
            )
        
        products = await self.product_repo.get_by_category_id(category.id)
        return [ProductResponse.model_validate(p) for p in products]
    
    async def create_product(self, product_data: ProductCreate) -> ProductResponse:
        """Создать новый продукт"""
        category = await self.category_repository.get_by_id(product_data.category_id)
        
        if not category:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Категории с ID {product_data.category_id} не существует."
            )
        
        product = await self.product_repository.create(product_data)
        return ProductResponse.model_validate(product)

    async def update_product(self, product_id: int, product_data: dict) -> ProductResponse:
        """Обновить продукт"""
        product = await self.product_repository.update(product_id, product_data)
        
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Продукт с ID {product_id} не найден."
            )
        
        return ProductResponse.model_validate(product)

    async def delete_product(self, product_id: int) -> bool:
        """Удалить продукт"""
        success = await self.product_repository.delete(product_id)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Продукт с ID {product_id} не найден."
            )
        
        return True