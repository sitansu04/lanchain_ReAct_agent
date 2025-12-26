from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

# from langchain_tavily import TavilyResults
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain.tools import tool
import os
# from tavily import TavilyClient
from langchain_tavily import TavilySearch

load_dotenv()
# tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# @tool(description="Search the web for real-time information using Tavily")
# def search(query: str) -> str:
tavily = TavilySearch()
@tool
def search_tool(query: str) -> str:
    """Search the web for information"""
    print(f"Searching the web for {query}")
    return tavily.run(query)

llm = ChatOpenAI(model="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"))
tools = [tavily]
agent = create_agent(llm, tools)

def main():
    print("Hello from langchain-project-tavily!")
    response = agent.invoke({"messages": HumanMessage(content="give me 2 job  openings for ai engineer in india")})
    print(response)


if __name__ == "__main__":
    main()
