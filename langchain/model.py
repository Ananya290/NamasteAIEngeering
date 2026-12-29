
import dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

from tools import menuTool, stockTool



# Load environment variables from .env file 
dotenv.load_dotenv()





llm = ChatGroq(
    model="openai/gpt-oss-20b",
    # temperature=0,
    # max_tokens=None,
    # reasoning_format="parsed",
    # timeout=None,
    # max_retries=2,
    # other params...
)

tools = [menuTool, stockTool]

modelWithTools = llm.bind_tools(tools)


# model = ChatOpenAI(
#     model="openai/gpt-oss-20b",
#     # api_key=dotenv.get_key(dotenv.find_dotenv(), "GROQ_API_KEY"),
#     api_key=os.getenv("GROQ_API_KEY")
#     # stream_usage=True,
#     # temperature=None,
#     # max_tokens=None,
#     # timeout=None,
#     # reasoning_effort="low",
#     # max_retries=2,
#     # api_key="...",  # If you prefer to pass api key in directly
#     # base_url="...",
#     # organization="...",
#     # other params...
# )
