from __future__ import annotations

from src.core.models import AgentState


class ResponseAgent:
    def run(self, state: AgentState) -> AgentState:
        intent = state.get("intent", "general_support")
        ctx = state.get("retrieved_context", [])
        result = state.get("automated_result", {})

        if intent == "password_reset":
            final = (
                f"I identified this as a password reset request. {result.get('message', '')} "
                "If you still cannot sign in after resetting, I can create a ticket for IT."
            )
        elif intent == "wifi_troubleshooting":
            steps = " ".join(ctx[:2]) if ctx else (
                "Restart the device, reconnect to Company-Secure, and test without VPN."
            )
            final = f"Here are the recommended WiFi troubleshooting steps: {steps}"
            if state.get("escalation_needed") and result.get("ticket_id"):
                final += f" I also created ticket {result['ticket_id']} because this may be a broader outage."
        elif intent == "vpn_issue":
            final = (
                f"I checked the VPN workflow. {result.get('finding', 'VPN instability detected.')} "
                "This has been flagged for human follow-up."
            )
        elif intent == "ticket_request":
            final = f"Your support request has been logged as {result.get('ticket_id', 'a new ticket')}."
        else:
            final = (
                "I can help with password resets, WiFi troubleshooting, VPN issues, and ticket creation. "
                "Please describe the issue in one sentence."
            )

        state["final_response"] = final
        state.setdefault("trace", []).append("ResponseAgent composed final response")
        return state
