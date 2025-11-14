from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from datetime import datetime
from .category import CategoryResponse

class ProductBase(BaseModel):
    
    name: str = Field(..., min_length = 5, max_length = 100, description = "Product name")
    description: Optional[str] = Field(None, max_length = 200, description = "Product description")
    price: float = Field(..., gt = 0, description = "Product price > 0")
    category_id: int = Field(..., gt = 0, description = "Category ID")
    image_url: Optional[str] = Field(None, description = "Product image URL")
    
class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    pass

class ProductResponse(ProductBase):
    
    id: int = Field(..., description = "Unique prodict ID")
    created_at: datetime = Field(..., description="Product creation timestamp")
    category: CategoryResponse = Field(..., description="Product category details")

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "name": "iPhone 15",
                "description": "Latest smartphone",
                "price": 999.99,
                "category_id": 1,
                "image_url": "/images/iphone15.jpg",
                "created_at": "2024-01-15T10:30:00Z",
                "category": {
                    "id": 1,
                    "name": "Electronics",
                    "slug": "electronics"
                }
            }
        }
    )  
    
    
class ProductListResponse(BaseModel):
    
    products: list[ProductResponse]
    total: int = Field(..., description = "Total number of products")
