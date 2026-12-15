
from fastmcp import FastMCP

mcp = FastMCP("Support Knowledge Server")

KNOWLEDGE = {
    "refund": "Customers can request refunds within 7 days of purchase.",
    "delivery": "Standard delivery usually takes 3 to 5 business days.",
    "password": "Users can reset their password through the account settings."
}

@mcp.tool()
def search_knowledge(query: str) -> str:
    """Search the support knowledge base."""
    query = query.lower()

    for keyword, answer in KNOWLEDGE.items():
        if keyword in query:
            return answer

    return "No matching knowledge article was found."

@mcp.tool()
def get_support_policy(topic: str) -> str:
    """Retrieve a support policy."""
    return search_knowledge(topic)

if __name__ == "__main__":
    mcp.run()
