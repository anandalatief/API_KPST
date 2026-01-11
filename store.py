from typing import Dict, Optional
from datetime import datetime
from uuid import uuid4
from models import Item, ItemCreate, ItemUpdate

class InMemoryStore:
    def __init__(self):
        self.items: Dict[str, Item] = {}

    def create(self, data: ItemCreate) -> Item:
        now = datetime.utcnow()
        item = Item(
            id=str(uuid4()),
            name=data.name,
            price=data.price,
            stock=data.stock,
            createdAt=now,
            updatedAt=now
        )
        self.items[item.id] = item
        return item

    def list(self):
        return list(self.items.values())

    def get(self, item_id: str) -> Optional[Item]:
        return self.items.get(item_id)

    def update(self, item_id: str, data: ItemUpdate) -> Optional[Item]:
        item = self.items.get(item_id)
        if not item:
            return None
        updated = item.dict()
        if data.name is not None:
            updated["name"] = data.name
        if data.price is not None:
            updated["price"] = data.price
        if data.stock is not None:
            updated["stock"] = data.stock
        updated["updatedAt"] = datetime.utcnow()
        self.items[item_id] = Item(**updated)
        return self.items[item_id]

    def delete(self, item_id: str) -> bool:
        return self.items.pop(item_id, None) is not None

# Instance global store
store = InMemoryStore()