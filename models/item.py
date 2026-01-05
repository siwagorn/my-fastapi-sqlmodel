from sqlmodel import SQLModel,Field

class ItemBase(SQLModel):
    name: str
    description: str | None = None
    price: float
    
class Item(ItemBase, table=True):
    __tablename__ = "items"
    id: int | None = Field(default=None, primary_key=True)
    
class ItemCreate(ItemBase):
    pass

class ItemRead(ItemBase):
    id: int