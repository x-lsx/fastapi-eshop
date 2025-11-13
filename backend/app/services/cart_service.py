from sqlalchemy.ext.asyncio import AsyncSession

from typing import List, Optional
from fastapi import status, HTTPException

from ..schemas.cart import CartResponse, CartItemCreate, CartItemUpdate
from ..repositories.cart_rep import CartRepository
from ..repositories.product_rep import ProductRepository
from ..models.user import User


class CartService:
    
    def __init__(self, db: AsyncSession):
        self.db = db
        self.cart_repository = CartRepository(db)
        self.product_repository = ProductRepository(db)
    
    async def get_user_cart(self, user: User) -> CartResponse:
        """Получить корзину текущего пользователя"""
        cart = await self.cart_repository.get_or_create_cart(user.id)
        return CartResponse.model_validate(cart)
    
    async def add_to_cart(self, user: User, item_data: CartItemCreate) -> CartResponse:
        """Добавляет item в корзину"""
        product = await self.product_repository.get_by_id(item_data.id)
        if not product:
            raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Product not found")
        
        cart = await self.cart_repository.get_or_create_cart(user.id)
        await self.cart_repository.add_item_by_id(cart.id, item_data)
        
        updated_cart = await self.cart_repository.get_cart_by_user_id(user.id)
        return CartResponse.model_validate(updated_cart)

    async def update_item_quantity(self, user: User, item_id: int, data: CartItemUpdate) -> CartResponse:
        """Обновить количество конкретного товара"""
        cart = await self.cart_repository.get_or_create_cart(user.id)

        item = await self.cart_repository.get_cart_item_by_id(item_id)
        if not item or item.cart_id != cart.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item not found in your cart",
            )

        await self.cart_repository.update_cart_item_quantity(item_id, data.quantity)

        updated_cart = await self.cart_repository.get_cart_by_user_id(user.id)
        return CartResponse.model_validate(updated_cart)

    async def remove_item(self, user: User, item_id: int) -> CartResponse:
        """Удалить конкретный товар из корзины"""
        cart = await self.cart_repository.get_or_create_cart(user.id)

        item = await self.cart_repository.get_cart_item_by_id(item_id)
        if not item or item.cart_id != cart.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item not found in your cart",
            )

        await self.cart_repository.remove_item_from_cart(item_id)

        updated_cart = await self.cart_repository.get_cart_by_user_id(user.id)
        return CartResponse.model_validate(updated_cart)

    async def clear_cart(self, user: User) -> bool:
        """Очистить корзину"""
        cart = await self.cart_repository.get_or_create_cart(user.id)
        cleared = await self.cart_repository.clear_cart(cart.id)
        if not cleared:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cart is already empty",
            )
        return True