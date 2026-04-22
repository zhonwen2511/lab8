import os
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch
from langchain.agents import create_agent

os.environ["OLLAMA_HOST"] = "127.0.0.1:11434"
os.environ["TAVILY_API_KEY"] = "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"

llm = ChatOllama(model="qwen3:0.6b")
tools = [TavilySearch(max_results=3)]
agent = create_agent(llm, tools)

question = "qwen3:0.6b模型什么时候发布的？"

print("=" * 60)
print("问题:", question)
print("=" * 60)

print("\n【方式一】直接调用Ollama本地大模型回答:")
print("-" * 40)
direct_response = llm.invoke(question)
print(direct_response.content)

print("\n【方式二】Agent调用工具回答:")
print("-" * 40)
agent_response = agent.invoke({"messages": [("user", question)]})
print(agent_response["messages"][-1].content)

print("\n【对比分析】")
print("-" * 40)
print("1. 直接调用: 模型基于训练数据回答，可能缺少最新信息")
print("2. Agent调用工具: 模型先调用搜索工具获取最新信息，再生成回答")
