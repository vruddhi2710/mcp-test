from mcp.server.fastmcp import FastMCP

server = FastMCP("MyFirstServer")

@server.tool()
def add(a: int, b: int) -> int:
    return a + b

@server.tool()
def greet(name: str) -> str:
    return f"Hello, {name}!"

server.run(transport="stdio")


