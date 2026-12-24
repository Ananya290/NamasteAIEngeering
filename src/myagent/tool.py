
import requests

def get_menu():
    """Fetch the restaurant menu from the backend API."""
    response = requests.get("http://127.0.0.1:8000/menu")
    response.raise_for_status()
    return response.json()


def get_stock(item_id):
    """Fetch the stock information for a specific menu item from the backend API."""
    response = requests.get(f"http://127.0.0.1:8000/stock/{item_id}")
    response.raise_for_status()
    return response.json()