import asyncio
from claude_agent_sdk import query, tool, create_sdk_mcp_server, ClaudeAgentOptions

@tool("calculator", "Evaluate an arithmetic expression", {"expression": str})
async def calculator(args):
    from agent import calculator as calc      # reuse YOUR safe calculator
    return {"content": [{"type": "text", "text": calc(args["expression"])}]}

server = create_sdk_mcp_server(name="demo", version="1.0.0", tools=[calculator])

async def main():
    options = ClaudeAgentOptions(
        mcp_servers={"demo": server},
        allowed_tools=["mcp__demo__calculator"],
    )
    async for message in query(prompt="What's 17% of 2,340?", options=options):
        print(message)

asyncio.run(main())