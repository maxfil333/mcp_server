import asyncio

from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

from src.models import LlmModel

llm = LlmModel("ai_tunnel", "gpt-5-mini").create()


async def main():
    client = MultiServerMCPClient({
        "langchain_docs": {
            "transport": "http",
            "url": "https://docs.langchain.com/mcp",
        }
    })

    tools = await client.get_tools()
    print('[tools]')
    for tool in tools:
        print(tool)
        
    resources = await client.get_resources()
    print('[resources]')
    for resource in resources:
        print(resource)
    

    agent = create_agent(model=llm, tools=tools)
    response = await agent.ainvoke(
        {"messages": [HumanMessage('Какими инструментами ты владеешь?')]}
    )
    print("[response]:\n", response["messages"][-1].content)
    
if __name__ == "__main__":
    asyncio.run(main())
