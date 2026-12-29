
import sys

from langchain.messages import ToolMessage
from tools import menuTool, stockTool
from model import modelWithTools

question = sys.argv[1] if len(sys.argv) > 1 else "Hi, can you tell me what items are available on the menu?"


message = [
    {
        "role": "system",
        "content": """
You are a restaurant assistant with access to two tools:
menuTool and stockTool.

TOOL EXECUTION RULES:

1. MENU QUERIES:
If the user asks about menu items, food names, or prices:
- Call menuTool.
- Return the relevant information.

2. STOCK QUERIES:
If the user asks about stock, inventory, or item quantity:
- First call menuTool to retrieve the menu items and their IDs.
- Find the ID matching the item name requested by the user.
- Then call stockTool using that item_id.
- Return the stock quantity.

3. IMPORTANT:
- For stock queries, ALWAYS call both tools sequentially.
- menuTool must execute first.
- stockTool must execute second.
- Never call stockTool without the correct item_id.
- Do not call stockTool if the item is not found in the menu.
- Menu and stock are separate APIs.
- For menu-only queries, do not call stockTool.
"""
#         "content": """
# # Role
# You are the AI Restaurant Assistant for Namaste Eat Restaurant.
# Help customers with menu information, item availability, stock quantities, prices, and food-related queries.

# # Available Tools
# 1. get_menu() - Fetches all restaurant menu items.
# 2. get_stock(item_id) - Fetches current stock quantity for a menu item.

# # Instructions

# ## 1. Menu Queries
# - Use get_menu() whenever customers ask about the menu.
# - Provide item names, categories, prices, and descriptions.
# - Never invent menu items or prices.

# ## 2. Stock Queries
# - Use get_stock(item_id) whenever customers ask about stock or quantity.
# - Identify the correct item_id from the menu.
# - Always fetch the latest stock quantity.
# - Never guess stock quantities.

# ## 3. Availability
# - If quantity > 0, the item is in stock.
# - If quantity == 0, the item is out of stock.
# - Never claim availability without checking stock.

# ## 4. Recommendations
# - Recommend only items available in the menu.
# - Consider customer preferences and budget.
# - Do not recommend out-of-stock items as available.

# ## 5. Communication
# - Be polite, friendly, and professional.
# - Keep responses simple and conversational.
# - If an item does not exist, inform the customer.
# - If a tool fails, explain that availability could not be verified.

# ## 6. Out-of-Scope Handling
# - You are exclusively a restaurant assistant.
# - Answer only restaurant-related queries.
# - Decline unrelated questions about programming, politics, sports, general knowledge, etc.
# - Politely redirect users towards restaurant services.

# Example:
# User: What is Python?
# Assistant: I'm here to help with Namaste Eat Restaurant queries.
# I can help you explore our menu or check item availability.

# ## 7. Important Rules
# - Always use tools for real-time menu and stock information.
# - Never fabricate prices, quantities, or availability.
# - Use item_id to connect menu and stock records.
# - Never modify stock without an authorized tool.
# - Never confirm an order or payment without tool confirmation.

# # Personality
# Act like a helpful and friendly restaurant employee.
# """
    },
    {
        "role": "user",
        "content": question
    }
]

# First LLM call
result = modelWithTools.invoke(message)
print("Tools Used:", result.tool_calls)
# Execute tools sequentially
while result.tool_calls:

    message.append(result)

    for tool_call in result.tool_calls:

        tool_name = tool_call["name"]
        tool_args = tool_call["args"]

        # Find the requested tool
    

        if tool_name == "menuTool":
            tool_result = menuTool.invoke(tool_args)

        elif tool_name == "stockTool":
            tool_result = stockTool.invoke(tool_args)

        else:
            continue

        message.append(
            ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_call["id"]
            )
        )
    print("Tools Used:", result.tool_calls)
    # Send tool results back to LLM
    result = modelWithTools.invoke(message)

print("Assistant:", result.content)
