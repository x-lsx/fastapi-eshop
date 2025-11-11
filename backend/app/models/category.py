from sqlalchemy import Integer, Text, ForeignKey, String, Boolean, func, DateTime
from sqlalchemy.orm import relationship, Mapped, mapped_column

from ..db import Base

class Category(Base):
    __tablename__ = "categories"
    
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    name: Mapped[str] = mapped_column(String(50), nullable = False, unique = True, index = True)
    slug: Mapped[str] = mapped_column(String(50), nullable = False, unique = True, index = True)
    
    products: Mapped[list["Product"]] = relationship("Product",back_populates = "category")
    
    def __repr__(self):
        return f"id: {self.id} name: {self.name}"
    