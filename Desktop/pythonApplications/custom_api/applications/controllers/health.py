from fastapi import APIRouter
from pydantic import BaseModel

health_router = APIRouter()

class Item(BaseModel):
    name: str

sample_data = [
    {"id": 1, "name": "Item One"},
    {"id": 2, "name": "Item Two"},
    {"id": 3, "name": "Item Three"},
]

@health_router.get("/health")
async def health_check():
    return sample_data

@health_router.get("/health/{item_id}")
async def get_item(item_id: int):
    for item in sample_data:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}

@health_router.post("/health")
async def create_item(item: Item):
    new_id = max(i["id"] for i in sample_data) + 1
    item = {"id": new_id, "name": item.name}
    sample_data.append(item)
    return item

@health_router.put("/health/{item_id}")
async def update_item(item_id: int, item: Item):
    for i in sample_data:
        if i["id"] == item_id:
            i["name"] = item.name
            return i
    return {"error": "Item not found"}

@health_router.delete("/health/{item_id}")
async def delete_item(item_id: int):
    for i in sample_data:
        if i["id"] == item_id:
            sample_data.remove(i)
            return {"message": "Item deleted"}
    return {"error": "Item not found"}