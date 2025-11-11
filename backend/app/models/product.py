from sqlalchemy import Integer, Text, ForeignKey, String, Boolean, func, DateTime, Float
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime
from ..db import Base

class Product(Base):
    __tablename__ = "products"
    
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    name: Mapped[str] = mapped_column(String(50), nullable = False, unique = True, index = True)
    description: Mapped[str] = mapped_column(Text, nullable = True)
    price: Mapped[float] = mapped_column(Float, nullable = False)
    image_url: Mapped[str] = mapped_column(String(500), nullable = True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    
    category: Mapped["Category"] = relationship("Category", back_populates="products")
    cart_items: Mapped[list["CartItem"]] = relationship("CartItem", back_populates="product")
    
    def __repr__(self):
        return f"id: {self.id} name: {self.name} price: {self.price}"