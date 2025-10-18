from typing import Dict, List, Optional
from .models import Item, ItemCreate, ItemUpdate

class Storage:
    def __init__(self) -> None:
        self._db: Dict[int, Item] = {}
        self._seq: int = 0

    def _next_id(self) -> int:
        self._seq += 1
        return self._seq

    def list_items(self) -> List[Item]:
        return list(self._db.values())

    def create_item(self, payload: ItemCreate) -> Item:
        item_id = self._next_id()
        item = Item(id=item_id, **payload.model_dump())
        self._db[item_id] = item
        return item

    def get_item(self, item_id: int) -> Optional[Item]:
        return self._db.get(item_id)

    def update_item(self, item_id: int, payload: ItemUpdate) -> Optional[Item]:
        if item_id not in self._db:
            return None
        updated = Item(id=item_id, **payload.model_dump())
        self._db[item_id] = updated
        return updated

    def delete_item(self, item_id: int) -> bool:
        if item_id not in self._db:
            return False
        del self._db[item_id]
        return True
