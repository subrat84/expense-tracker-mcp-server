import random
from fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("Local-MCP-Server")


@mcp.tool()
def roll_dice() -> int:
    """Roll a dice and return a random number between 1 and 6."""
    return random.randint(1, 6)


@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")