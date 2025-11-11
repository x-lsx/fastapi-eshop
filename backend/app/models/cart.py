from typing import List
from sqlalchemy import Integer, Text, ForeignKey, String, Boolean, func, DateTime, Float
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime

from ..db import Base


class Cart(Base):
    __tablename__ = "carts"
    
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user: Mapped["User"] = relationship("User", back_populates = "cart")
    cart_items: Mapped[List["CartItem"]] = relationship("CartItem", back_populates = "cart")
    
    @property
    def total_price(self) -> float:
        """Общая стоимость корзины"""
        return sum(item.total_price for item in self.cart_items)
    
    @property
    def total_items(self) -> int:
        """Общее количество товаров в корзине"""
        return sum(item.quantity for item in self.cart_items)  
    
    def __repr__(self):
        return f"Cart of the user with ID {self.user_id}"
    
class CartItem(Base):
    __tablename__ = "cart_items"
    
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    cart_id: Mapped[int] = mapped_column(ForeignKey("carts.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column(Integer)
    cart: Mapped["Cart"] = relationship("Cart", back_populates = "cart_items")
    product: Mapped["Product"] = relationship("Product", back_populates="cart_items")    
    
    @property
    def total_price(self) -> float:
        """Вычисляемая стоимость позиции"""
        return self.quantity * self.product.price 
    def __repr__(self):
        return f"CartItem(id={self.id}, product_id={self.product_id}, quantity={self.quantity})"