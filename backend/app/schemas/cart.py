from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Any, List, Optional
from datetime import datetime

from ..models.cart import CartItem, Cart

from .product import ProductResponse


class CartBase(BaseModel):
    """Базовая схема для корзины"""
    user_id: int = Field(..., gt=0, description="User ID")


class CartItemBase(BaseModel):
    """Базовая схема для продуктов в корзине"""
    product_id: int = Field(..., gt=0, description="Product ID")
    quantity: int = Field(..., gt=0, description="Items quantity")


class CartCreate(CartBase):
    """Схема для создания корзины"""
    pass


class CartItemCreate(CartItemBase):
    """Схема для создания продуктов в корзине"""
    pass


class CartItemResponse(CartItemBase):
    """Схема для ответа Продуктов в корзине"""
    id: int = Field(..., gt=0, description="Cart item ID")
    cart_id: int = Field(..., gt=0, description="Cart ID")
    product: ProductResponse = Field(..., description="Product detail")

    unit_price: float = Field(..., description = "Item price")
    total_price: float = Field(..., description = "Total price for this item")
    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="before")
    @classmethod
    def calculate_prices(cls, data: Any) -> Any:
        """Вычисляем цены при валидации"""
        if isinstance(data, CartItem):
            data.unit_price = data.product.price
            data.total_price = data.quantity * data.product.price
        return data

class CartResponse(CartBase):
    """Схема для ответа Корзины"""
    id: int = Field(..., gt=0, description="Cart ID")
    created_at: datetime = Field(..., description="Cart creation date")
    items: List[CartItemResponse] = Field(default=[], description="Detail items in cart")

    total_items: float = Field(..., description="Total number of items in cart")
    total_price: float = Field(..., description="Total price for this item")
    
    model_config = ConfigDict(from_attributes=True)
    
    @model_validator(mode="before")
    @classmethod
    def calculate_totals(cls, data: Any) -> Any:
        """Считаем общую стоимость и количество"""
        if isinstance(data, Cart):
            data.total_items = sum(item.quantity for item in data.cart_items)
            data.total_price = sum(item.quantity * item.product.price for item in data.cart_items)
        return data

class CartItemUpdate(BaseModel):
    """Схема для обновления продуктов в корзине"""
    quantity: int = Field(..., gt=0, le=100, description="New quantity")
    
    model_config = ConfigDict(from_attributes=True)

