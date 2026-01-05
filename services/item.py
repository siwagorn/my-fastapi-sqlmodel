from sqlmodel import Session,select
from models.item import Item, ItemCreate

def create_item(session: Session, data: ItemCreate):
    item = Item.model_validate(data)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item

def get_items(session: Session):
    return session.exec(select(Item)).all()

def get_item(session: Session, item_id: int):
    return session.get(Item, item_id)

def update_item(session: Session,item_id: int,data: ItemCreate):
    item = session.get(Item, item_id)
    if not item:
        return None
    
    for key, value in data.model_dump().items():
        setattr(item, key, value)
        
    session.commit()
    session.refresh(item)
    return item

def delete_item(session: Session, item_id: int):
    item = session.get(Item, item_id)
    if not item:
        return None
    
    session.delete(item)
    session.commit()
    return item