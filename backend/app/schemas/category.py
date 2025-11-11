from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class CategoryBase(BaseModel):
    
    name: str = Field(..., min_length = 3, max_length = 50, description = "Category name")
    slug: str = Field(..., min_length = 3, max_length = 70, description = "Friendly-url")
    
    
class CategoryCreate(CategoryBase):
    
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    slug: Optional[str] = Field(None, min_length=2, max_length=70)

class CategoryResponse(CategoryBase):
    
    id: int = Field(..., description = "Unique category id")
    
    model_config = ConfigDict(
        from_attributes=True,  
        json_schema_extra={
            "example": {
                "id": 1,
                "name": "Electronics", 
                "slug": "electronics"
            }
        }
    )