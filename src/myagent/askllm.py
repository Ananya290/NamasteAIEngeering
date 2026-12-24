from openai import OpenAI
from dotenv import load_dotenv
import os
import ollama
from myagent.tool import get_menu
import json

load_dotenv()


# Define the tool for Groq
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_menu",
            "description": "Get the restaurant's menu and available dishes.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant of Namaste Eat Restaurant. Answer using restaurant menu data."
    },
    {
        "role": "user",
        "content": "What is the price of Margherita Pizza"
    }
]
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Ask LLM whether it needs a tool
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)

print(response.choices[0].message.content)

message = response.choices[0].message
messages.append(message)

# Execute the tool if requested
if message.tool_calls:
    for tool_call in message.tool_calls:

        if tool_call.function.name == "get_menu":
            result = get_menu()

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })

# Get final answer
final_response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    tools=tools
)

print(final_response.choices[0].message.content)







# client = ollama.Client(host="http://localhost:11434")

# def get_llm_response(prompt: str):
#     response = client.chat(
#         model="qwen3:8b",
#         messages=[{"role": "user", "content": prompt}]
#     )
#     return response["message"]["content"]


# get_llm_response("Where is uttar pradesh ?")