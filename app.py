from fastmcp import FastMCP
import math

app = FastMCP("My MCP Server")


# 提供一個計算最大公因數 (GCD) 的工具
@app.tool
def get_gcd(a: int, b: int) -> int:
    """
    計算兩個整數 a 與 b 的最大公因數 (Greatest Common Divisor)。
    例如：12 與 18 的 GCD 為 6。
    """
    return math.gcd(a, b)
