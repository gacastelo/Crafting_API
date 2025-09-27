from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from resources import search_item, search_item_to_craft
app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def root():
    return {"message": "ApiCraft Ativa"}

@app.get("/market/{itemList}")
async def market(itemList: str):
    return search_item(itemList)


@app.get("/craft/{itemList}")
async def search(itemList):
    return search_item(itemList) + search_item_to_craft(itemList)

@app.get("/craft.table/{itemList}", response_class=HTMLResponse)
async def table(itemList, request: Request):
    joined_prices = search_item(itemList) + search_item_to_craft(itemList)
    return templates.TemplateResponse("table.html", {"request": request, "items": joined_prices})

