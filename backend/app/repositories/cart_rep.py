from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import List, Optional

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
    
    