from src.core.orchestrator import SupportOrchestrator


orchestrator = SupportOrchestrator()


def test_password_reset_flow() -> None:
    state = orchestrator.handle("jdoe", "I forgot my password and need a reset")
    assert state["intent"] == "password_reset"
    assert "Password reset link sent" in state["final_response"]


def test_wifi_troubleshooting_flow() -> None:
    state = orchestrator.handle("jdoe", "My WiFi says connected but I have no internet")
    assert state["intent"] == "wifi_troubleshooting"
    assert "troubleshooting steps" in state["final_response"]


def test_wifi_outage_escalates() -> None:
    state = orchestrator.handle("jdoe", "WiFi is still not working for everyone on my floor")
    assert state["intent"] == "wifi_troubleshooting"
    assert state["escalation_needed"] is True
    assert state["automated_result"]["ticket_id"] == "INC-1042"
