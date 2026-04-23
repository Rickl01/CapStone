from __future__ import annotations

import re

from src.core.models import AgentState


class IntakeAgent:
    def run(self, state: AgentState) -> AgentState:
        msg = state["user_message"].lower()
        intent = "general_support"
        entities = {}

        if "password" in msg and ("reset" in msg or "forgot" in msg or "lock" in msg):
            intent = "password_reset"
        elif "wifi" in msg or "internet" in msg or "network" in msg:
            intent = "wifi_troubleshooting"
        elif "vpn" in msg:
            intent = "vpn_issue"
        elif "ticket" in msg or "escalate" in msg:
            intent = "ticket_request"

        device_match = re.search(r"(laptop|desktop|mac|windows)", msg)
        if device_match:
            entities["device"] = device_match.group(1)

        state["intent"] = intent
        state["entities"] = entities
        state.setdefault("trace", []).append(f"IntakeAgent classified intent as {intent}")
        return state
