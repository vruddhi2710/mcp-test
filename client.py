import sys, os, asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# FILE = "/Users/vruddhi.sanghvi/Downloads/Python/MCP"
# server = StdioServerParameters(command=sys.executable, args=[os.path.join(FILE, "server.py")])


async def _call(name: str, args: dict) -> str:          
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            
            print("Tools:", [t.name for t in tools.tools])
            result = await session.call_tool(name, args)
            print("Result:", result)
            return result.content[0].text


def call_tool(name: str, args: dict) -> str:             
    return asyncio.run(_call(name, args))


print("add(5, 3) =", call_tool("add", {"a": 5, "b": 3}))
print("greet ->", call_tool("greet", {"name": "Vruddhi"}))



# async def main():
#     async with stdio_client(server) as (read, write):         
#         async with ClientSession(read, write) as session:
#             await session.initialize()
#             await session.list_tools()                         

#             result = await session.call_tool("add", {"a": 5, "b": 3})
#             print("add(5, 3) =", result.content[0].text)

#             result = await session.call_tool("greet", {"name": "Vruddhi"})
#             print("greet ->", result.content[0].text)          


# asyncio.run(main())                                            