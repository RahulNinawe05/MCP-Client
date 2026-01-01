from fastmcp import FastMCP

mcp = FastMCP("MathServer")

def _to_number(x):
    """Convertn int/float/str to float"""

    try:
        return float(x)
    except Exception:
        raise ValueError(f"Invalid Number: {x}")

@mcp.tool
def add(a,b):
    """Add two Number """
    a , b = _to_number(a), _to_number(b)
    return a + b

@mcp.tool
def sub(a,b):
    """Sub Two Number """
    a , b = _to_number(a), _to_number(b)
    return a - b

@mcp.tool
def mul(a,b):
    """Multiplication Two Number """
    a , b = _to_number(a), _to_number(b)
    return a * b

@mcp.tool
def div(a,b):
    """Divide two Number """
    a , b = _to_number(a), _to_number(b)
    return a / b

if __name__ == "__main__":
    mcp.run()