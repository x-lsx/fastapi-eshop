from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..db import get_db

from ..services.cart_service import CartService
from ..schemas.cart import CartResponse, CartItemCreate, CartItemUpdate, CartItemResponse
from ..models.user import User
from ..utils.user_jwt import get_current_user

router = APIRouter(prefix = '/cart', tags = ['cart'])

@router.get("/", response_model=CartResponse)
async def get_cart(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    service = CartService(db)
    return await service.get_user_cart(current_user.id)

@router.post("/add", response_model = CartItemResponse)
async def add_item(data: CartItemCreate, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    service = CartService(db)
    return await service.add_to_cart(current_user, data)

@router.put("/update/{item_id}", response_model = CartItemResponse)
async def update_item(item_id: int, data: CartItemUpdate, current_user: User = Depends(get_current_user),  db: AsyncSession = Depends(get_db)):
    service = CartService(db)
    return await service.update_item_quantity(current_user, item_id, data)

@router.delete("/delete/{item_id}", response_model = CartItemResponse)
async def remove_item(item_id: int, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    service = CartService(db)
    return await service.remove_item(current_user,item_id)

@router.delete("/clear", status_code = status.HTTP_204_NO_CONTENT)
async def clear(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    service = CartService(db)
    return await service.clear_cart(current_user)