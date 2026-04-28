from __future__ import annotations

import os
import sys
import statistics
import time

# Add the project root to Python path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.core.orchestrator import SupportOrchestrator


TEST_CASES = [
    {
        "user_id": "jdoe",
        "message": "I forgot my password and need a reset",
        "expected_intent": "password_reset",
    },
    {
        "user_id": "jdoe",
        "message": "My WiFi says connected but I have no internet",
        "expected_intent": "wifi_troubleshooting",
    },
    {
        "user_id": "jdoe",
        "message": "My VPN keeps disconnecting this morning",
        "expected_intent": "vpn_issue",
    },
    {
        "user_id": "jdoe",
        "message": "WiFi is still not working for everyone on my floor",
        "expected_intent": "wifi_troubleshooting",
    },
]


def main() -> None:
    orchestrator = SupportOrchestrator()
    latencies = []
    correct = 0
    escalations = 0

    for case in TEST_CASES:
        start = time.perf_counter()
        state = orchestrator.handle(case["user_id"], case["message"])
        elapsed = (time.perf_counter() - start) * 1000
        latencies.append(elapsed)

        if state.get("intent") == case["expected_intent"]:
            correct += 1

        if state.get("escalation_needed"):
            escalations += 1

        print("-" * 80)
        print("Message:", case["message"])
        print("Intent:", state.get("intent"))
        print("Escalation:", state.get("escalation_needed"))
        print("Response:", state.get("final_response"))
        print(f"Latency: {elapsed:.2f} ms")

    accuracy = correct / len(TEST_CASES)
    avg_latency = statistics.mean(latencies)

    print("\nSUMMARY")
    print(f"Intent accuracy: {accuracy:.2%}")
    print(f"Average latency: {avg_latency:.2f} ms")
    print(f"Escalations triggered: {escalations}/{len(TEST_CASES)}")


if __name__ == "__main__":
    main()
