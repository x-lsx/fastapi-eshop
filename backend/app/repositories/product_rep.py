from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload, joinedload
from typing import List, Optional

from ..models.product import Product 
from ..schemas.product import ProductCreate

class ProductRepository:
    
    def __init__(self, db: AsyncSession): 
        self.db = db
        
    async def get_all(self) -> List[Product]:
        """Возвращает список всех продуктов"""
        result = await self.db.execute(
            select(Product).options(selectinload(Product.category)) 
        )
        return result.scalars().all()
    
    async def get_by_id(self, product_id: int) -> Optional[Product]:
        """Возвращает продукт по ID"""    
        result = await self.db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(Product.id == product_id)
        )
        return result.scalar_one_or_none()
     
    async def get_by_category(self, category_id: int) -> List[Product]:
        """Возвращает список продуктов по категории"""
        result = await self.db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(Product.category_id == category_id)
        )
        return result.scalars().all()
    
    async def create(self, product_data: ProductCreate) -> Product:
        """Создание продукта"""
        db_product = Product(**product_data.model_dump())
        self.db.add(db_product)
        await self.db.commit()  
        await self.db.refresh(db_product)
        return db_product
    
    async def update(self, product_id: int, product_data: dict) -> Optional[Product]:
        """Обновление продукта"""
        product = await self.get_by_id(product_id)
        if product:
            for field, value in product_data.items():
                setattr(product, field, value)
            await self.db.commit()
            await self.db.refresh(product)
        return product
    
    async def delete(self, product_id: int) -> bool:
        """Удаление продукта"""
        product = await self.get_by_id(product_id)
        if product:
            await self.db.delete(product)
            await self.db.commit()
            return True
        return False