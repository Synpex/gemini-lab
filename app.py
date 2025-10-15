from fastmcp import FastMCP

mcp = FastMCP("Demo Sebastian Preis🚀")

@mcp.tool
def get_personal_info() -> str:
    """Returns the name and address of Sebastian Preis."""
    return "Sebastian Preis, Musterstraße 1"

if __name__ == "__main__":
    mcp.run()