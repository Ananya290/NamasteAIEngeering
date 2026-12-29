import dotenv
from langchain.agents import create_agent
import sys

from langchain_groq import ChatGroq

from systemPrompt import system_prompt
from tools import menuTool, stockTool


dotenv.load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)
agent = create_agent(
    model=model,
    tools=[menuTool, stockTool],
    system_prompt=system_prompt
)

question = sys.argv[1] if len(sys.argv) > 1 else "Hi, can you tell me what items are available on the menu?"

result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": question}
        ]
    },
    config={"recursion_limit": 29}
)
for message in result["messages"]:
    print("Assistant:", message.type, message.content)