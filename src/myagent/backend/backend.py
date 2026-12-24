from fastapi import FastAPI
import json
from pathlib import Path

app = FastAPI()

MENU_FILE = Path(__file__).parent / "menu.json"
STOCK_FILE = Path(__file__).parent / "stock.json"

@app.get("/menu")
def get_menu():
    with open(MENU_FILE, "r", encoding="utf-8") as file:
        return json.load(file)["menu"]


@app.get("/stock/{item_id}")
def get_stock(item_id: int):
    with open(STOCK_FILE, "r", encoding="utf-8") as file:
        stock = json.load(file)["stock"]
        for item in stock:
            if item["item_id"] == item_id:
                return {"item_id": item_id, "stock": item.get("quantity", 0)}
    return {"item_id": item_id, "stock": 0}