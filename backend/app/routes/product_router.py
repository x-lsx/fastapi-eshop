from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..utils.user_jwt import get_current_superuser

from ..db import get_db
from ..services.product_service import ProductService
from ..services.category_service import CategoryService
from ..schemas.product import ProductCreate, ProductResponse, ProductUpdate

router = APIRouter(prefix = '/products', tags = ['products'])

@router.get("", response_model=List[ProductResponse], status_code = status.HTTP_200_OK)
async def get_all_products(db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    return await service.get_all_products()

@router.get("/category/{slug}", response_model=List[ProductResponse], status_code = status.HTTP_200_OK)
async def get_products_by_slug(slug: str, db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    return await service.get_products_by_category_slug(slug)

@router.get("/{product_id}", response_model = ProductResponse, status_code = status.HTTP_200_OK)
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    return await service.get_product_by_id(product_id)

@router.post("/", response_model=ProductResponse)
async def create_product(data: ProductCreate, db: AsyncSession = Depends(get_db), user = Depends(get_current_superuser)):
    service = ProductService(db)
    return await service.create_product(data)

@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(product_id: int, data: ProductUpdate, db: AsyncSession = Depends(get_db), user = Depends(get_current_superuser)):
    service = ProductService(db)
    return await service.update_product(product_id, data)