from app.mcp_tools.local_tools import LocalToolAdapter

class MCPToolClient:
    def __init__(self):
        self.local = LocalToolAdapter()
    def call(self, tool_name: str, arguments: dict):
        return self.local.call(tool_name, arguments)
