from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func
from sqlalchemy.orm import selectinload
from typing import Dict, List, Optional

from ..models.cart import Cart, CartItem
from ..schemas.cart import CartCreate, CartItemCreate, CartItemUpdate


class CartRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_cart_by_user_id(self, user_id: int) -> Cart:

        result = await self.db.execute(
            select(Cart)
            .options(selectinload(Cart.cart_items)
                     .selectinload(CartItem.product))
            .where(Cart.user_id == user_id)
        )
        return result.scalar_one_or_none()
    
    async def create_cart(self, user_id: int) -> Cart:
        """Создать новую корзину"""
        cart = Cart(user_id=user_id)
        self.db.add(cart)
        await self.db.commit()
        await self.db.refresh(cart)
        return cart
    
    async def get_or_create_cart(self, user_id: int) -> Cart:
        """Получить или создать корзину"""
        cart = await self.get_cart_by_user_id(user_id)
        if not cart:
            cart = await self.create_cart(user_id)
        return cart
    
    async def get_cart_item_by_id(self, item_id: int) -> Optional[CartItem]:
        """Получить элемент корзины по ID"""
        result = await self.db.execute(
            select(CartItem)
            .options(selectinload(CartItem.product))
            .where(CartItem.id == item_id)
        )
        return result.scalar_one_or_none()
    
    async def get_cart_item_by_product_id(self, cart_id: int, product_id: int) -> Optional[CartItem]:
        """Получить элемент корзины по product_id"""
        result = await self.db.execute(
            select(CartItem)
            .where(and_(CartItem.cart_id == cart_id, CartItem.product_id == product_id))
        )
        return result.scalar_one_or_none()
    async def add_item_by_id(self, cart_id: int, item_data: CartItemCreate) -> CartItem:
        
        existing_item = await self.get_cart_item_by_product_id(cart_id, item_data.product_id)
        
        if existing_item:
            existing_item.quantity += item_data.quantity
            await self.db.commit()
            await self.db.refresh(existing_item)
            return existing_item
        
        new_item = CartItem(
            cart_id = cart_id,
            product_id = item_data.product_id,
            quantity = item_data.quantity
        )
        self.db.add(new_item)
        await self.db.commit()
        await self.db.refresh(new_item)
        return new_item
    
    async def update_cart_item_quantity(self, item_id: int, quantity: int) -> Optional[CartItem]:
        """Обновить количество товара в корзине"""
        cart_item = await self.get_cart_item_by_id(item_id)
        if cart_item:
            cart_item.quantity = quantity
            await self.db.commit()
            await self.db.refresh(cart_item)
        return cart_item
    
    async def remove_item_from_cart(self, item_id: int) -> bool:
        """Удалить товар из корзины"""
        cart_item = await self.get_cart_item_by_id(item_id)
        if cart_item:
            await self.db.delete(cart_item)
            await self.db.commit()
            return True
        return False
    
    async def clear_cart(self, cart_id: int) -> bool:
        """Очистить корзину"""
        result = await self.db.execute(
            select(CartItem).where(CartItem.cart_id == cart_id)
        )
        items = result.scalars().all()
        
        if items:
            for item in items:
                await self.db.delete(item)
            await self.db.commit()
            return True
        return False