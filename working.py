from fastapi import FastAPI, Path, Query   
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

class UpdateItem(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    brand: Optional[str] = None;

class Item(BaseModel):
    name: str
    price: float
    brand: Optional[str] = None
    
        
# GET
# POST
# PUT
# DELETE
# python -m uvicorn working:app --reload

inventory = {}

@app.get("/")
def home():
    return {"Data" : "Testing" }

@app.get("/about")
def about():
    return {"Data" : "About"}

@app.get("/get-item/{item_id}")
def get_item(item_id : int = Path(..., description="The id of the item"), gt=0):
    if(item_id not in inventory):
        return {"Error": "Item id is required"}
    return inventory[item_id]

@app.get("/get-by-name/{item_name}")
def get_item_by_name(item_name: str = Path(..., description="The name of the item")):
    if item_name is None:
        return {"Error": "Item name is required"}
    for item_id in inventory:
        if inventory[item_id].name == item_name:
            return inventory[item_id]
    return {"Error": "Item not found"}

@app.post("/create-item/{item_id}")
def create_item(item_id : int, item : Item):
    if(item_id in inventory):
        return {"Error": "Item already exists"}
    
  #  inventory[item_id] = {item.name : item.price, "brand": item.brand}
    inventory[item_id] = item
    return inventory[item_id]

@app.put("/update-item/{item_id}")
def update_item(item_id : int, item : UpdateItem):
    if(item_id not in inventory):
        return {"Error": "Item not found"}
    
    if item.name != None:
        inventory[item_id].name = item.name
    
    if item.price != None:
        inventory[item_id].price = item.price
        
    if item.brand != None:
        inventory[item_id].brand = item.brand
        
    return inventory[item_id]            

@app.delete("/delete-item")
def delete_item(item_id : int = Query(..., description="The id of the item to delete"), gt = 0):
    if(item_id not in inventory):
        return {"Error": "Item not found"}
    
    del inventory[item_id]
    return {"Success": "Item deleted successfully"}