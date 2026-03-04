from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")


class Data(object):
    name = "test"

    def run(self):
        return "abc"


@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name}!"

@mcp.tool
def foo() -> list:
    return [1, 2, 3]

@mcp.tool
def par(name) -> Data:
    d = Data()
    d.name = name
    return d


if __name__ == "__main__":
    mcp.run()
