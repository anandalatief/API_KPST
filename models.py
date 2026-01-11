from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# Model untuk membuat item baru (input dari user)
class ItemCreate(BaseModel):
    name: str = Field(min_length=1)        
    price: float = Field(ge=0)              
    stock: int = Field(ge=0)            

# Model lengkap item (output ke user)
class Item(ItemCreate):
    id: str                                
    createdAt: datetime                    
    updatedAt: datetime                      

# Model untuk update item (boleh sebagian field saja)
class ItemUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = Field(default=None, ge=0)
    stock: Optional[int] = Field(default=None, ge=0)