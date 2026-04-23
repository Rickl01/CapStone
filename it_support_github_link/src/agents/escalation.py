from __future__ import annotations

from src.core.models import AgentState


class EscalationAgent:
    def run(self, state: AgentState) -> AgentState:
        state.setdefault("trace", []).append(
            f"EscalationAgent escalation_needed={state.get('escalation_needed', False)}"
        )
        return state
