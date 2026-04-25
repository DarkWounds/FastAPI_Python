from fastapi import FastAPI, Path   

app = FastAPI()

# GET
# POST
# PUT
# DELETE

inventory = {
    1: {
        "name" : "Milk",
        "price" : 3.99,
        "brand" : "Regular"
    }    
}

@app.get("/")
def home():
    return {"Data" : "Testing" }

@app.get("/about")
def about():
    return {"Data" : "About"}

@app.get("/get-item/{item_id}")
def get_item(item_id : int = Path(..., description="The id of the item")):
    if(item_id not in inventory):
        return {"Error": "Item id is required"}
    return inventory[item_id]

@app.get("/get-by-name/{item_name}")
def get_item_by_name(item_name : str = Path(..., description="The name of the item")):
    if item_name is None:
        return {"Error": "Item name is required"}
    for item_id in inventory:
        if inventory[item_id]["name"] == item_name:
            return inventory[item_id]
    return {"Error": "Item not found"}