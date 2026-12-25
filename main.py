from fastapi import FastAPI, Body, status
from fastapi.responses import HTMLResponse, JSONResponse
from pip._internal.cli import status_codes

app = FastAPI()

menu = [
    {
        "id": 1,
        "name": "Margherita Pizza",
        "category": "Pizza",
        "price": 12.99,
        "available": True
    },
    {
        "id": 2,
        "name": "Pepperoni Pizza",
        "category": "Pizza",
        "price": 14.99,
        "available": False
    },
    {
        "id": 3,
        "name": "BBQ Chicken Pizza",
        "category": "Pizza",
        "price": 16.99,
        "available": True
    },
    {
        "id": 4,
        "name": "Garlic Bread",
        "category": "Appetizer",
        "price": 5.99,
        "available": False
    }
]

@app.get("/api/menu")
def get_menu(category:str=None,status:bool=None, sort:str=None):
    #QUERY PARAMETERS
    result=[]
    for item in menu:
        if category and category.lower() != item["category"].lower():
            continue
        if status is not None and status != item["available"]:
            continue
        result.append(item)

    if sort == "asc":
        result.sort(key=lambda item: item["price"])
    elif sort == "desc":
        result.sort(key=lambda item: item["price"], reverse=True)
    return result

@app.get("/api/menu/{id}")
#PATH PARAMETERS
def get_menu_item(id: int):
    for item in menu:
        if item["id"] == id:
            return item
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"error": "Menu item not found"})


@app.post("/api/menu")
def create_menu_item(item=Body()):
    menu.append(item)
    return {"message": "Menu item created", "item": item}

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home():
    html = "<h1>🍉Restaurant Menu</h1>"
    for item in menu:
        status = "Available" if item["available"] else "Not available"
        statuscolor = "green" if item["available"] else "red"
        html += f'''
             <div style="border:1px solid #ccc; padding:20px; width:300px; border-radius: 8px; margin-top:20px;">
                <h3>{item["name"]}</h3>
                <p>Price: ${item["price"]}</p>
                <p>Category: {item["category"]}</p>
                <p>Status: <span style="color:{statuscolor};font-weight:bold">
                    {status}</span>
                </p>
              </div>
            
        '''
    return html

@app.put("/api/menu/{id}")
def update_menu_item(id: int, updated_item=Body()):
    for index, item in enumerate(menu):
        if item["id"] == id:
            menu[index]=updated_item
            return {"message": "Menu item updated", "item": updated_item}
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"message": "Menu item not found"})

@app.delete("/api/menu/{id}")
def delete_menu_item(id: int):
    for item in menu:
        if item["id"] == id:
            menu.remove(item)
            return {"message": "Menu item deleted", "item": item}
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"message": "Menu item not found" })