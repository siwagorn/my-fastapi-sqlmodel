from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from db.session import get_session
from models.item import Item, ItemCreate, ItemRead
from services import item as item_service

router = APIRouter(prefix="/items", tags=["items"])

@router.post("/", response_model=ItemRead)
def create_item(
    data: ItemCreate,
    session: Session = Depends(get_session)
):
    return item_service.create_item(session, data)

@router.get("/", response_model=list[ItemRead])
def list_items(session: Session = Depends(get_session)):
    return item_service.get_items(session)

@router.get("/{item_id}", response_model=ItemRead)
def get_item(item_id: int, session:Session = Depends(get_session)):
    item = item_service.get_item(session, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.put("/{item_id}", response_model=ItemRead)
def update_item(
    item_id: int,
    data: ItemCreate,
    session: Session = Depends(get_session)
):
    item = item_service.update_item(session, item_id, data)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.delete("/{item_id}", response_model=ItemRead)
def delete_item(item_id: int, session: Session = Depends(get_session)):
    item = item_service.delete_item(session, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item