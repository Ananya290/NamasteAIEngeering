Day -1########################################### 
AI agent = Intellegence + Action 


uv init --package
uv add fastapi
uv add "uvicorn[standard]"
.venv\Scripts\Activate.ps1
uv add --dev pytest ruff mypy
uv add python-dotenv
uv add openai
uv add ollama

uv run python main.py

for ollama - ollama run qwen3:8b

Day -2#####################################################
uv add fastapi uvicorn requests
uv run uvicorn myagent.backend.backend:app --reload
uv add requests

Day- 3 ###########Episode -4
create langChain folder
uv add langchain
uv add langchain-openai
pip install -U langchain-groq
uv add langchain-groq python-dotenv


Episode-5######################################################

bindTools
