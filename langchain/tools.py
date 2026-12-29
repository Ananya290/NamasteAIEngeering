from langchain.tools  import tool
from myagent.backend.backend import get_menu, get_stock

@tool("menuTool")
def menuTool():
    """Fetch and return all menu items with their names, IDs and prices."""

    menuTool = get_menu()
    return menuTool


@tool("stockTool")
def stockTool(item_id: int):
    """Fetch the current stock quantity using the item ID provided by the customer.
    Use this tool independently. Do not call menuTool before calling stockTool."""

    stockTool = get_stock(item_id)
    return stockTool


