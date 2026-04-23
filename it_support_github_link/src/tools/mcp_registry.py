from __future__ import annotations

from typing import Any, Callable, Dict


class MCPToolRegistry:
    """MCP-style tool registry.

    This simulates a Model Context Protocol integration layer by standardizing how
    tools are discovered and called. In a production system, these could map to
    GitHub, Jira, ServiceNow, Okta, or internal automation services.
    """

    def __init__(self) -> None:
        self.tools: Dict[str, Callable[..., Dict[str, Any]]] = {
            "create_ticket": self.create_ticket,
            "reset_password": self.reset_password,
            "check_vpn_logs": self.check_vpn_logs,
        }

    def call(self, tool_name: str, **kwargs: Any) -> Dict[str, Any]:
        if tool_name not in self.tools:
            raise ValueError(f"Unknown tool: {tool_name}")
        return self.tools[tool_name](**kwargs)

    def create_ticket(self, title: str, description: str, priority: str = "medium") -> Dict[str, Any]:
        return {
            "status": "created",
            "ticket_id": "INC-1042",
            "title": title,
            "priority": priority,
            "description": description,
        }

    def reset_password(self, user_id: str) -> Dict[str, Any]:
        return {
            "status": "success",
            "user_id": user_id,
            "message": f"Password reset link sent to {user_id}@company.com",
        }

    def check_vpn_logs(self, user_id: str) -> Dict[str, Any]:
        return {
            "status": "reviewed",
            "user_id": user_id,
            "finding": "Repeated disconnects detected from home ISP between 08:15 and 08:27.",
        }
