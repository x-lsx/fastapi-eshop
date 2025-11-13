from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..db import get_db
from ..services.category_service import CategoryService
from ..services.user_service import UserService
from ..schemas.category import CategoryResponse, CategoryCreate, CategoryUpdate

router = APIRouter(prefix = '/categories', tags = ['categories'])

@router.get("", response_model = List[CategoryResponse], status_code = status.HTTP_200_OK)
async def get_categories(db: AsyncSession = Depends(get_db)):
    service = CategoryService(db)
    return await service.get_all_categories()

@router.get("/{category_id}", response_model = CategoryResponse)
async def get_category(category_id: int, db: AsyncSession = Depends(get_db)):
    service = CategoryService(db)
    return await service.get_category_by_id(category_id)

