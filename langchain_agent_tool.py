import os
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch
from langchain.agents import create_agent

os.environ["OLLAMA_HOST"] = "127.0.0.1:11434"
os.environ["TAVILY_API_KEY"] = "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"

llm = ChatOllama(model="qwen3:0.6b")

tools = [TavilySearch(max_results=3)]

agent = create_agent(llm, tools)

question = "2026世界杯在哪里举办？"
response = agent.invoke({"messages": [("user", question)]})
print("Agent调用工具回答:", response["messages"][-1].content)